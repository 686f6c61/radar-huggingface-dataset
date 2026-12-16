# cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-GGUF

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-GGUF es un adaptador LoRA en formato GGUF para llama.cpp que aplica una edicion de pesos ("weight editing") sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario cowWhySo como candidato experimental (v0.2.1) dentro de un proyecto de investigacion sobre edicion de pesos en modelos MoE, y no es un modelo entrenado con gradientes: es una conversion del adaptador PEFT SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA a un formato que llama.cpp puede cargar en tiempo de ejecucion.

La idea central de SwiftCut no es podar el modelo, sino recortar el delta de pesos entre Swift-Qwen4 y Qwen4: se conservan 107 direcciones de esa diferencia y se aplican sobre 71 matrices de atencion, manteniendo intacta la arquitectura y el numero de parametros de Qwen4. El adaptador se aplica sobre un GGUF "stock" de Qwen4-35B-A3B que el usuario ya tenga, y llama-server permite alternar entre el modelo base y la version editada por peticion mediante el parametro de escala del adaptador.

Su relevancia es fundamentalmente metodologica: demuestra como convertir un adaptador PEFT con proyecciones separadas (`in_proj_qkv` e `in_proj_z`) al tensor fusionado `attn_qkv_gate` que usan los GGUF de Qwen4, y documenta verificaciones matematicas y de layout. El alcance practico es limitado: no hay resultados medidos en esta configuracion de runtime y el propio autor pide tratar las salidas como no fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (formato GGUF) sobre un modelo base MoE Qwen4-35B-A3B; no es un modelo completo |
| Parametros totales | No disponible para el adaptador (el repo ocupa 0.0 GB); el modelo base se denomina 35B-A3B pero el recuento no esta verificado |
| Parametros activos | No disponible (el modelo base es MoE, segun la nomenclatura A3B, sin cifra verificada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Factores LoRA en FP32; el GGUF base de referencia usado en las comprobaciones es UD-Q3_K_XL (unsloth/Qwen4-35B-A3B-GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no entrena nada: es una edicion de pesos derivada de la diferencia entre Swift-Qwen4-35B-A3B y Qwen4-35B-A3B. Se extraen 107 direcciones de ese delta y se aplican a 71 matrices de atencion, con identificador de investigacion `first_2`. El resultado conserva la arquitectura y el numero de parametros del modelo base, que es un transformer MoE segun las etiquetas del repo.

La conversion a GGUF resuelve un problema tecnico concreto: `convert_lora_to_gguf.py` de llama.cpp escribe `in_proj_qkv` e `in_proj_z` como adaptadores separados (`attn_qkv` y `attn_gate`), pero los GGUF de Qwen4 almacenan esas proyecciones como un unico tensor fusionado `attn_qkv_gate`, por lo que llama.cpp rechaza la salida. Este archivo une cada par en un solo adaptador `attn_qkv_gate`: cuando ambas mitades estan presentes, el rango es 4 y B se duplica, de modo que el escalado alpha/rank de llama.cpp sigue dando exactamente 1. Las 71 matrices editadas se convierten en 58 pesos adaptados.

Las comprobaciones se ejecutaron en CPU contra unsloth/Qwen4-35B-A3B-GGUF UD-Q3_K_XL (revision 3260a77d6f): cada actualizacion adaptada coincide exactamente con la actualizacion PEFT B·A tras el reordenamiento de filas del conversor; los pesos base descomprimidos coinciden con los de Hugging Face en el orden del conversor (con un error Q8_0 de aproximadamente 0.8%) y no en el orden original; los 58 pesos adaptados existen en la base con formas coincidentes; y llama-server carga el adaptador, con log-probabilidades iguales a la base a escala 0 y distintas a escala 1.

## Capacidades

- Aplicacion de una edicion de pesos en tiempo de ejecucion sobre un GGUF de Qwen4-35B-A3B ya existente, sin necesidad de re-cuantizar ni de regenerar el modelo.
- Conmutacion entre modelo base y modelo editado por peticion: llama-server permite cambiar la escala del adaptador (`"lora": [{"id": 0, "scale": 0}]`) o mediante `POST /lora-adapters`; la edicion congelada usa escala 1.
- Compatibilidad con llama.cpp en builds que soporten Qwen4 con pesos fusionados `attn_qkv_gate` (comprobado con el commit e73bdeb3436c60a96ed02f8649078298ee5deea1).
- Las capacidades de generacion de texto, razonamiento, codigo o tool calling son las del modelo base Qwen4-35B-A3B; el adaptador no anade capacidades nuevas y la model card no documenta ninguna.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento propias de este adaptador.

## Casos de uso

- Investigacion en edicion de pesos: aplicar el delta SwiftCut sobre un GGUF stock y comparar log-probabilidades o salidas frente al modelo base con escala 0 y escala 1, para validar el metodo `first_2` en un entorno de inferencia real.
- Evaluacion A/B en un mismo servidor: cargar una sola instancia de llama-server con el adaptador y alternar la escala por peticion, de modo que un mismo despliegue sirva tanto al modelo base como al editado sin duplicar memoria.
- Reproduccion de experimentos: el repo incluye BUILD.json y SHA256SUMS con revisiones, hashes y versiones de software, lo que permite reproducir las comprobaciones de matematica, reordenamiento, layout y runtime sobre las revisiones fijadas.
- Estudio de eficiencia en generacion: en el experimento previo con la edicion fusionada en pesos FP16, base y SwiftCut resolvieron 48/48 problemas matematicos retenidos y los tokens generados bajaron de 27.884 a 22.717 (18,53%), por lo que el adaptador sirve para replicar ese tipo de medicion en otras configuraciones.
- Desarrollo de herramientas de conversion: el conversor `lora_gguf.py` del repositorio de investigacion puede usarse como referencia para convertir otros adaptadores PEFT con proyecciones separadas a tensores fusionados de Qwen4.
- Pruebas de integracion en pipelines de llama.cpp: verificar que un build concreto soporta Qwen4 y adaptadores LoRA fusionados antes de desplegar variantes editadas del modelo en un entorno de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta configuracion de runtime. La model card indica explicitamente que "this runtime configuration has no measured results". El unico dato experimental citado corresponde a un experimento anterior con la edicion fusionada en pesos de atencion FP16:

| Metrica | Base | SwiftCut (edicion fusionada FP16) |
|---|---|---|
| Problemas matematicos retenidos resueltos | 48/48 | 48/48 |
| Tokens generados totales | 27.884 | 22.717 (-18,53%) |

Codigo, planificacion, escritura, otros dominios y tiempo de pared no fueron medidos. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para el adaptador: no disponible; el repo ocupa 0.0 GB y los factores se almacenan en FP32, pero no se publica el numero de parametros del adaptador.
- VRAM para el modelo base: no disponible en la informacion proporcionada. El ejemplo de uso emplea un GGUF UD-Q3_K_XL dividido en dos shards (`Qwen4-35B-A3B-UD-Q3_K_XL-00001-of-00002.gguf`), lo que implica un modelo de decenas de miles de millones de parametros cuantizado a 3 bits; el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos a partir de el.
- GPU recomendadas: no disponible. Las comprobaciones del adaptador se ejecutaron en CPU; no se documentan pruebas en GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; depende del GGUF base elegido y de su cuantizacion, no del adaptador.
- Opciones de despliegue: llama.cpp, concretamente `llama-server` con el flag `--lora`, en builds que soporten Qwen4 con pesos fusionados `attn_qkv_gate`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card senala que el adaptador anade una pequena multiplicacion de matrices en cada capa adaptada y que el tiempo de pared no se midio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-GGUF | Adaptador LoRA GGUF sobre Qwen4-35B-A3B | No disponible (base 35B-A3B sin verificar) | No disponible | Apache 2.0 | Edicion de pesos en runtime, 58 pesos adaptados |
| SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF | GGUF completo con la edicion ya aplicada | No disponible | No disponible | Apache 2.0 | No cargar el adaptador sobre este archivo: aplicaria la edicion dos veces |
| SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA | Adaptador PEFT original | No disponible | No disponible | Apache 2.0 | Origen de la conversion; requiere flujo Hugging Face/PEFT |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B-A3B segun nomenclatura, sin verificar | No disponible | Apache 2.0 | Modelo stock sobre el que se aplica el adaptador |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Configuracion de runtime sin resultados medidos: el propio autor indica que esta configuracion no tiene mediciones y que las salidas deben tratarse como no fiables.
- No es un modelo podado: conserva arquitectura y numero de parametros de Qwen4; cualquier expectativa de reduccion de memoria o de latencia por "recorte" es incorrecta.
- Riesgo de doble aplicacion: no cargar este adaptador sobre SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF, que ya contiene la edicion.
- Dependencia de build: requiere una version de llama.cpp que soporte Qwen4 con pesos fusionados `attn_qkv_gate`; builds sin ese soporte rechazan el adaptador.
- Precision: el GGUF stock UD-Q3_K_XL almacena las matrices de atencion objetivo en Q8_0 y el adaptador anade la actualizacion sin redondear en FP32; el comportamiento puede diferir del experimento previo con pesos FP16 fusionados.
- Cobertura de evaluacion muy limitada: solo se midio matemeticas en el experimento anterior; codigo, planificacion, escritura y otros dominios no se evaluaron.
- Sesgos y alucinaciones: no se documentan sesgos especificos del adaptador; los del modelo base Qwen4-35B-A3B no se detallan en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0, con las licencias upstream incluidas y las modificaciones documentadas en CHANGES.md; verificar el cumplimiento de las condiciones de Qwen4 y de Swift-Qwen4 al redistribuir.
- Caracter experimental: etiquetado como "experimental candidate" v0.2.1 y con fines de investigacion; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA-GGUF
- Adaptador PEFT original: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-LoRA
- GGUF completo con la edicion aplicada: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Swift-Qwen4-35B-A3B (origen del delta): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- GGUF base usado en las comprobaciones: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de investigacion: https://github.com/whit3rabbit/qwen4-weight-lab
- Metodo de holdout: https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Herramienta de conversion: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/tools/lora_gguf.py
- Instrucciones de uso con llama.cpp: https://github.com/whit3rabbit/qwen4-weight-lab#use-the-lora-with-llamacpp-on-a-gguf-you-already-have
