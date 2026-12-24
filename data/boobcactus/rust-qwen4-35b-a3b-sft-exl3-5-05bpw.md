# boobcactus/rust-qwen4-35b-a3b-sft-exl3-5.05bpw

## Resumen

rust-qwen4-35b-a3b-sft-exl3-5.05bpw es una cuantizacion EXL3 a 5,05 bits por peso del modelo boobcactus/rust-qwen4-35b-a3b-sft, un ajuste fino completo de Qwen/Qwen4-35B-A3B especializado en instrucciones de Rust. El modelo base es un transformer MoE de tipo qwen4_moe con arquitectura multimodal (pipeline image-text-to-text) y una torre de texto de 35.000 millones de parametros junto a una tabla de n-gramas de 20.000 millones congelada durante el entrenamiento.

El ajuste fino entreno la totalidad de la torre de texto con expert parallelism sobre 8 GPU B200 durante una epoca, usando un subconjunto del 40 % (193.493 de 483.733 filas) del dataset privado boobcactus/rust-sft-metaset. La cuantizacion EXL3 esta calibrada sobre 384 conversaciones, la mitad de ellas de Rust, con la tabla de n-gramas en K=8 (ngram_embedding.safetensors, 21 GB).

Es relevante para desarrolladores que quieran desplegar un modelo especializado en generacion y asistencia de codigo Rust en local con ExLlamaV3 o TabbyAPI, reduciendo el peso del repositorio a 45,2 GB mediante cuantizacion y streaming de la tabla de n-gramas desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal, image-text-to-text) |
| Parametros totales | 12.144.293.504 (metadatos del Hub); modelo base Qwen4-35B-A3B con torre de texto de 35B y tabla de n-gramas de 20B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rows de entrenamiento de hasta 16.384 tokens) |
| Tipos de cuantizacion | EXL3 a 5,05 bits por peso (-b 5.05 -hq 2 -hb 6 -mb 4 -vb 6 -eb 6) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (ExLlamaV3) + ngram_embedding.safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con pipeline image-text-to-text, tags qwen4_moe y endpoint compatible. El ajuste fino se realizo con Halo 1.3.1 sobre la torre de texto completa de 35B con expert parallelism sobre 8 dispositivos (ep_size=8, dp_size=8), una epoca, learning rate 5e-6 con schedule coseno y 32 pasos de warm-up, 32 filas empaquetadas por paso, filas de hasta 16.384 tokens y 456 pasos de optimizador. La tabla de n-gramas de 20B se mantuvo congelada.

Los datos provienen de una muestra aleatoria con semilla del 40 % de las filas de entrenamiento de boobcactus/rust-sft-metaset (privado): 193.493 de 483.733 filas; las filas que superan max_row_length_tokens se descartan. La perdida paso de 0,512 en el paso 1 (mean_token_accuracy 0,8658 con 322.661 tokens de salida sin enmascarar) a 0,2927 en el paso 455 (128.696.197 tokens de salida sin enmascarar). La cuantizacion EXL3 se calibro con 384 conversaciones, la mitad de Rust. El chat template es Qwen Sharp para Qwen4 v1.0.1 (chat_template.jinja), que con ausencia de turno de sistema inyecta un system prompt de concision y abre cada respuesta con etiquetas think vacias.

## Capacidades

- Generacion de texto y codigo, con especializacion en instrucciones y codigo Rust.
- Razonamiento de tipo conversacional con etiquetas think vacias al inicio de cada respuesta.
- Soporte multimodal image-text-to-text segun el pipeline declarado.
- Uso de tabla de n-gramas de 20B en K=8 para prediccion aumentada por n-gramas.
- Integracion con servidores OpenAI-compatibles mediante TabbyAPI.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo Rust en produccion: el modelo fue ajustado sobre instrucciones Rust y puede integrarse en editores o servidores OpenAI-compatibles (TabbyAPI) para autocompletar y refactorizar codigo Rust, aprovechando el sesgo de concision del chat template.
- Servidor local de generacion de codigo con ExLlamaV3: desplegando el formato EXL3 a 5,05 bits con streaming de la tabla de n-gramas desde NVMe se reduce el requisito de VRAM y se sirve un modelo de 35B en una estacion de trabajo.
- Pipelines de CI/CD para Rust: el modelo puede revisar fragmentos de codigo Rust, proponer parches o generar tests en pipelines automatizados donde se disponga de GPU con suficiente memoria.
- Evaluacion comparativa de fine-tunes sobre Qwen4: el repo sirve como checkpoint de referencia para medir el efecto de entrenar solo la torre de texto con la tabla de n-gramas congelada.
- Prototipado de asistentes conversacionales especializados: con contexto de filas de hasta 16.384 tokens durante el entrenamiento, adecuado para conversaciones de codigo moderadamente largas.
- Experimentacion en memoria de largas secuencias: el uso de un chat template con etiquetas think vacias y system prompt de concision permite forzar respuestas breves en entornos con presupuesto de tokens ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ninguna evaluacion de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con EXL3 a 5,05 bits por peso sobre aproximadamente 35B de parametros, el peso cuantizado ronda los 22 GB, pero es un calculo orientativo y no un dato publicado.
- GPU recomendadas: no disponibles; el entrenamiento uso 8 GPU B200 con expert parallelism.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: ExLlamaV3 v1.7.5 o superior, o TabbyAPI como servidor OpenAI-compatible.
- Streaming de la tabla de n-gramas: activado por defecto (EXL3_NGRAM_STREAM=1) y requiere lectura desde NVMe; EXL3_NGRAM_STREAM=0 mantiene la tabla en RAM de host.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluacion del modelo; no hay cifras de calidad publicadas.
- El ajuste fino se realizo solo sobre el 40 % del dataset (193.493 de 483.733 filas), y el repositorio de la muestra se elimino el 2026-12-23.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan indicados.
- El chat template Qwen Sharp para Qwen4 v1.0.1 debe usarse tal cual, ya que inyecta un system prompt de concision y etiquetas think vacias; usarlo con otro template altera el comportamiento del modelo.
- El formato EXL3 requiere ExLlamaV3 v1.7.5 o superior; versiones anteriores no son compatibles.
- La tabla de n-gramas (21 GB) con streaming por defecto exige almacenamiento NVMe y puede impactar la latencia si el disco no es rapido.
- Riesgo de sesgos y alucinacion: no documentado, pero aplicable a un fine-tune especializado en Rust sin evaluacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/boobcactus/rust-qwen4-35b-a3b-sft-exl3-5.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Safetensors de origen citado: boobcactus/rust-qwen4-35b-a3b-sft
- Dataset citado: boobcactus/rust-sft-metaset (privado, muestra eliminada el 2026-12-23)
- Repositorio, paper, blog y demo adicionales: no disponibles en la informacion proporcionada
