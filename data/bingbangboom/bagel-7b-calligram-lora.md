# bingbangboom/bagel-7b-calligram-lora

## Resumen

BAGEL-7B-MoT Calligram LoRA es un adaptador PEFT (LoRA) sobre el modelo base ByteDance-Seed/BAGEL-7B-MoT, desarrollado por el usuario bingbangboom. Su proposito es transformar un tema breve, por ejemplo "an owl in winter", en un caligrama: prosa compuesta en una cuadricula monoespaciada de 22 filas cuya silueta reproduce el sujeto indicado. El adaptador no modifica la generacion de imagen del modelo base; solo ajusta los expertos de comprension para que escriban texto que encaje fila a fila en la forma dibujada.

La relevancia del proyecto es acotada pero tecnica: demuestra como un LoRA pequeno (80,7 M parametros entrenables, el 0,57 % de los 14,2 B totales) puede especializar un modelo multimodal Mixture-of-Transformers en una tarea creativa muy concreta sin tocar los expertos de generacion de imagen. El pipeline completo combina generacion de imagen, un juez SigLIP para seleccionar la mejor silueta y decodificacion restringida para forzar que cada linea de prosa respete el ancho de su fila.

El modelo esta pensado para poesia concreta, arte ASCII y escritura creativa en ingles. No es un modelo de proposito general: es un adaptador de tarea unica que depende del checkpoint completo de BAGEL-7B-MoT (unos 29 GB) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Mixture-of-Transformers (base BAGEL-7B-MoT con expertos separados `und` y `moe_gen` en cada capa Qwen2MoTDecoderLayer) |
| Parametros totales | 14,2 B (modelo base); adaptador LoRA de 80,7 M entrenables (0,57 %) |
| Parametros activos | no disponible (el modelo base es MoT, no MoE clasico; la model card no desglosa activos por forward) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en su formato original) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT, no fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre las proyecciones del experto de comprension (`und`) del modelo base: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en las 28 capas del decoder, lo que suma 196 proyecciones adaptadas. Los expertos de generacion de imagen (`*_moe_gen`) no se tocan: el regex objetivo no puede alcanzarlos y una comprobacion `assert_no_moe_gen_lora` lo verifica en tiempo de carga. El rango es 32, alpha 64 y dropout 0,05. El adaptador se distribuye sin fusionar, de modo que las etapas de planificacion visual y dibujo de silueta se ejecutan dentro de `disable_adapter()` y producen exactamente la salida del BAGEL-7B-MoT original.

El pipeline tiene cuatro etapas. Primero, el base elige un sujeto concreto y dibujable de una a cuatro palabras a partir del tema. Segundo, genera K siluetas candidatas en blanco y negro a 512x512 con 30 pasos (K = 2 por defecto). Tercero, cada silueta se convierte en un plano de 22 filas con spans de longitud de ejecucion y SigLIP (`ViT-SO400M-14-SigLIP-384`) clasifica cada plano valido contra el sujeto y los sustantivos distractores de `siglip_labels.json`, priorizando el reconocimiento estricto y luego una recompensa densa de rango/margen. Cuarto, el LoRA escribe las lineas `ending:` y `beats:` y, mediante decodificacion restringida (Decoder v1.5, con lookahead exacto de fila, final fijado y spans con mascara de longitud), genera un `<row>` por fila del plano. La model card no detalla el volumen ni la composicion del dataset de entrenamiento del adaptador.

## Capacidades

- Generacion de caligramas: convierte un tema corto en prosa monoespaciada de 22 filas que rellena la silueta del sujeto.
- Planificacion visual: delega en el BAGEL base la eleccion del sujeto dibujable y la generacion de siluetas candidatas.
- Seleccion Best-of-K con SigLIP: clasifica y ordena siluetas por reconocibilidad zero-shot frente al sujeto y distractores.
- Decodificacion restringida: garantiza que cada linea respete el ancho de su fila y permite fijar la frase final (`--ending`).
- Escritura creativa en ingles: prosa breve con estructura de beats y final planificados.
- Renderizado a imagen: genera el caligrama como texto, como PNG con DejaVu Sans Mono y como panel comparativo con la silueta cruda.
- Control de generacion: parametros de temperatura y top-p para prosa, temperatura de planificacion, semilla, override de sujeto y relleno solido de huecos.
- No soporta tool calling, function calling ni razonamiento multi-paso general; es un adaptador de tarea unica.

## Casos de uso

- Poesia concreta generativa: dado un tema, producir un caligrama listo para publicacion en texto o PNG. El pipeline completo gestiona sujeto, silueta y composicion sin intervencion manual.
- Arte ASCII y tipografico: usar el texto monoespaciado de 22 filas como base para carteles, portadas o piezas de diseno generativo, con el PNG y el panel de comparacion como material de revision.
- Prototipado de instalaciones interactivas: integrar `generate.py` en una aplicacion que reciba un tema del usuario y devuelva el caligrama renderizado, aprovechando la semilla y el override de sujeto para resultados reproducibles.
- Investigacion en decodificacion restringida: el Decoder v1.5 con lookahead exacto de fila y spans enmascarados sirve como referencia para estudiar generacion con restricciones estructurales estrictas.
- Evaluacion de adaptadores PEFT sobre arquitecturas MoT: el diseno `und`-only con comprobacion en carga es un ejemplo reproducible de como especializar solo un subconjunto de expertos sin alterar el resto.
- Docencia y demostraciones de IA creativa: el flujo de cuatro etapas (sujeto, silueta, plano, prosa) es didactico para explicar como se combinan vision, seleccion zero-shot y generacion de texto en un solo sistema.
- Generacion de material editorial tematico: producir caligramas por lotes con semillas fijas para suplementos, blogs o redes, controlando el sujeto con `--subject-override`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: en GPUs de 40 GB o mas (A100 80 GB o 40 GB+) todo el modelo reside en GPU. En GPUs de 24 GB como la L4, el flag `--offload-moe-gen auto` (por defecto) mantiene los expertos `*_moe_gen` en RAM de CPU fijada y los transmite a la GPU en cada forward; se recomiendan al menos 40 GB de RAM de sistema.
- GPUs recomendadas: A100 80 GB o 40 GB+ para ejecucion completa en GPU; L4 de 24 GB con offload de los expertos de generacion.
- Consumer GPU: no se documenta soporte en GPUs de consumo; el checkpoint base pesa unos 29 GB y el offload exige 40 GB de RAM de sistema.
- Despliegue: el repositorio incluye `generate.py` como punto de entrada CLI y `runtime.py` para la carga de BAGEL y el attach LoRA seguro para MoT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Aceleracion: `flash-attn` nativo es opcional; si falta, `generate.py` instala un shim de PyTorch SDPA antes de importar BAGEL.
- Latencia y throughput: no disponibles. La model card solo indica que con offload la generacion de imagen es mas lenta y que los resultados son identicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT Calligram LoRA | 14,2 B base + 80,7 M adaptador | no disponible | Caligramas (texto + imagen) | apache-2.0 | Hugging Face |
| ByteDance-Seed/BAGEL-7B-MoT | 14,2 B | no disponible | Multimodal generacion de imagen y texto | no disponible en la informacion | Hugging Face |
| Alternativas de poesia concreta o arte ASCII | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Tarea unica: el adaptador solo produce caligramas en ingles; no es un modelo de proposito general ni soporta conversacion, codigo o razonamiento.
- Dependencia del base: requiere descargar ByteDance-Seed/BAGEL-7B-MoT (unos 29 GB) y clonar el repositorio oficial de BAGEL para funcionar.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: la prosa la genera el LoRA bajo restricciones de longitud por fila, pero la coherencia semantica con el sujeto no esta garantizada por el pipeline.
- Calidad visual variable: la seleccion de silueta depende de SigLIP y del numero de candidatos K; con `--no-siglip` se usa el primer candidato valido, lo que puede degradar el reconocimiento.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial, pero la licencia del modelo base BAGEL-7B-MoT no se detalla en la informacion disponible y debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de mantenimiento continuado.
- En GPUs de 24 GB el offload de los expertos de generacion ralentiza la generacion de imagen y exige RAM de sistema suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingbangboom/bagel-7b-calligram-lora
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Repositorio oficial de BAGEL: https://github.com/ByteDance-Seed/Bagel
- Ejemplo visual (showcase): https://huggingface.co/bingbangboom/bagel-7b-calligram-lora/blob/main/examples/showcase.png
