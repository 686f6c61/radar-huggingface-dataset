# Kelsey1217/Wan2.2-TI2V-5B-NPU-BFP16

## Resumen

Wan2.2-TI2V-5B-NPU-BFP16 es una redistribucion de los pesos del modelo Wan2.2 TI2V-5B de Wan-AI, convertidos al formato propietario `vgf-npu-weights-1` para su ejecucion en las NPU de los procesadores AMD Ryzen AI de la serie 300. El paquete lo publica el usuario Kelsey1217 e incluye el transformer con un LoRA de cuatro pasos fusionado, el codificador de texto UMT5 y el codificador y decodificador VAE.

El modelo cubre generacion de video a partir de texto (text-to-video) y a partir de imagen (image-to-video) en cuatro pasos de inferencia. Su relevancia radica en que permite ejecutar un modelo de generacion de video de 5B en hardware de consumo con NPU AMD en lugar de GPU dedicada, lo que amplia el acceso a la generacion de video local. Los pesos son de 8 bits y el repositorio ocupa 14,4 GB.

Importante: el archivo safetensors emplea un layout propio de VigenFlow que otras herramientas no pueden cargar directamente; es necesario usar el instalador del proyecto VigenFlow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (texto-a-video / imagen-a-video), pipeline Wan2.2 TI2V con LoRA de 4 pasos fusionado |
| Parametros totales | 14.358.111.496 segun metadatos del Hub (el nombre del modelo indica 5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP16 / 8-bit segun metadatos y tag `8-bit` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout propietario `vgf-npu-weights-1` (no cargable por herramientas estandar) |

## Arquitectura y entrenamiento

Se trata de una derivacion del modelo Wan2.2 TI2V-5B de Wan-AI, un modelo de difusion para generacion de video a partir de texto e imagen. Sobre los pesos base se ha fusionado el adaptador LoRA `Wan2.2-5B-NonAR-DMD-4Step-LoRA-r64-iter1600` publicado por Perflow-Shuai, que reduce la generacion a 4 pasos mediante destilacion tipo DMD con rango r64 y 1600 iteraciones. El paquete tambien incorpora el codificador de texto UMT5 y los componentes VAE.

La conversion a `vgf-npu-weights-1` reorganiza los tensores para los programas NPU del worker de VigenFlow, especificos para AMD Ryzen AI de la serie 300. No se dispone de datos sobre el numero de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada. El autor remite al archivo Notice para los detalles de atribucion y cambios realizados.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Inferencia en 4 pasos gracias al LoRA destilado integrado.
- Codificacion de prompts con el codificador de texto UMT5 incluido.
- Codificacion y decodificacion de video con el VAE incluido.
- Ejecucion en NPU de AMD Ryzen AI 300-series mediante el worker de VigenFlow.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de video generativo en portatiles con Ryzen AI 300: el modelo permite generar clips a partir de prompts de texto directamente en la NPU, sin GPU discreta.
- Animacion de imagenes fijas: usando image-to-video se pueden convertir ilustraciones o fotos en clips animados, util para creadores que trabajan con material grafico existente.
- Generacion de fondos y b-roll para redes sociales: el flujo de 4 pasos reduce el coste por generacion, adecuado para iterar rapido sobre prompts.
- Aplicaciones de escritorio locales de creacion de video: VigenFlow puede integrar el modelo como motor de generacion sin depender de servicios en la nube.
- Demos de investigacion sobre modelos de difusion de video en hardware NPU: permite estudiar el rendimiento de estos modelos en aceleradores x86 sin CUDA.
- Cadenas de contenido multimedia offline: en entornos sin conexion a internet, el paquete de 14,4 GB instalado con `prepare_base.exe` habilita generacion local.
- Evaluacion de adaptadores LoRA de destilacion: al llevar fusionado el LoRA de 4 pasos, sirve para comparar calidad y latencia frente a la inferencia multi-paso del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de procesadores AMD Ryzen AI de la serie 300 (segun la model card).
- Tamanio del paquete: 14,4 GB en disco, cuantizado a 8 bits / BFP16.
- GPU dedicadas compatibles: no disponible; el layout de pesos esta disenado para NPU Ryzen AI y no para CUDA.
- Despliegue en GPU consumer: el paquete tal cual no se puede cargar en GPUs estandar; para ello habria que usar los pesos originales de Wan-AI/Wan2.2-TI2V-5B.
- Opciones de despliegue: exclusivamente el worker de VigenFlow y su instalador `prepare_base.exe` (parte del repositorio github.com/jia1217/vigenflow). vLLM, llama.cpp, Ollama o TGI no son aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|
| Kelsey1217/Wan2.2-TI2V-5B-NPU-BFP16 | 14,36 B totales (nombre: 5B) | vgf-npu-weights-1 | NPU Ryzen AI 300 | Apache 2.0 |
| Wan-AI/Wan2.2-TI2V-5B | 5B (denominacion comercial) | safetensors estandar | GPU con CUDA | Apache 2.0 |
| Otras variantes Wan2.2 TI2V-5B con LoRA | segun adaptador | safetensors | GPU con CUDA | segun adaptador |

La diferencia clave frente a los pesos originales es el formato de pesos y la integracion del LoRA de 4 pasos: el paquete NPU gana viabilidad en Ryzen AI pero pierde compatibilidad con el ecosistema GPU/Diffusers. En cuanto a las alternativas de otras familias de modelos de video de tamano similar, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de formato: los pesos usan `vgf-npu-weights-1` y no se pueden cargar con Diffusers, ComfyUI, vLLM ni llama.cpp.
- Dependencia de VigenFlow: el worker y los programas NPU se distribuyen por separado; sin ese proyecto el paquete no es utilizable.
- Hardware restringido: solo funciona en NPU AMD Ryzen AI 300-series; requiere Windows segun el instalador `.exe` citado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero debe revisarse el archivo Notice del repositorio para conocer todos los cambios y atribuciones de terceros.
- Sin datos de benchmarks ni de evidencia de calidad generativa publicados por el autor.
- Idiomas no declarados en los metadatos; el comportamiento multilingue del codificador UMT5 no esta documentado en esta ficha.
- Riesgo de alucinacion visual y sesgos heredados del modelo base Wan2.2 y de su dataset de entrenamiento, que no se detalla.
- Historial del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin versionado comunitario ni verificacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kelsey1217/Wan2.2-TI2V-5B-NPU-BFP16
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Adaptador LoRA de 4 pasos: https://huggingface.co/Perflow-Shuai/Wan2.2-5B-NonAR-DMD-4Step-LoRA-r64-iter1600
- Repositorio VigenFlow: https://github.com/jia1217/vigenflow
