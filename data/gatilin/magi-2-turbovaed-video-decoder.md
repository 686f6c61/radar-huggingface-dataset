# gatilin/magi-2-turbovaed-video-decoder

## Resumen

`gatilin/magi-2-turbovaed-video-decoder` es una redistribucion no oficial del decodificador de video TurboVAED de MAGI-2, desarrollado originalmente por Sand AI (SANDAI PTE. LIMITED). No es un modelo generativo autonomo: es un componente de la tuberia video MAGI-2 que transforma latentes normalizados producidos por el VAE de Wan2.2 en fotogramas RGB. El repositorio conserva los bytes de pesos y la configuracion originales sin cambios y anade un punto de entrada para cargar el modelo en CPU.

El componente es relevante para desarrolladores e investigadores que quieran reutilizar el decodificador de video de MAGI-2 de forma aislada, por ejemplo en canalizaciones de reconstruccion, inspeccion de latentes o pruebas deterministas sin ejecutar el muestreo de difusion completo. El modelo ocupa 0,4 GB en el Hub, contiene 107.122.892 parametros y se distribuye en formato safetensors en precision float32.

La ficha debe leerse con cautela: el autor no ha publicado evaluaciones de calidad generativa ni de movimiento, y la licencia comunitaria de MAGI restringe el uso comercial sin autorizacion escrita previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de video TurboVAED (componente MAGI-2, no disponible el detalle interno) |
| Parametros totales | 107.122.892 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; opera sobre secuencias de latentes [B, 48, T, H, W] |
| Tipos de cuantizacion | No disponible; el checkpoint se almacena en torch.float32 |
| Idiomas soportados | No disponible (modelo de vision/video, no de lenguaje) |
| Licencia | magi-model-community-license (non-commercial, requiere autorizacion para uso comercial) |
| Formato de pesos | safetensors (80 tensores, 107.122.892 entradas escalares) |

## Arquitectura y entrenamiento

El modelo es el decodificador TurboVAED liberado por separado dentro de la tuberia MAGI-2. Recibe latentes normalizados del VAE de Wan2.2 con forma `[B, 48, T, H, W]` y reconstruye una salida RGB `[B, 3, 4T-3, 16H, 16W]` mediante ventanas temporales solapadas, lo que permite procesar secuencias de mas duracion que una ventana individual. No incluye codificador.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion proporcionada. Tampoco se documentan innovaciones de attention o decodificacion especulativa; el autor indica unicamente que los bytes de pesos y la configuracion proceden sin cambios del checkpoint `sand-ai/MAGI-2-TurboVAED` (commit `e7146127...`). La modificacion local se limita a un punto de entrada de carga en CPU y a utilidades de verificacion.

## Capacidades

- Reconstruccion de video RGB a partir de latentes de Wan2.2 VAE.
- Procesado de secuencias temporales mediante ventanas solapadas (salida `4T-3` fotogramas a partir de `T` latentes).
- Reescalado espacial fijo de 16x en alto y ancho.
- Ejecucion en CPU y en GPU con PyTorch (`torch.inference_mode`).
- Verificacion determinista de tensores y de la pasada forward mediante `verify.py`.
- No es un modelo de texto, codigo, matematicas, vision-lenguaje, tool calling ni agentes.
- No incorpora thinking mode, audio ni capacidades multilingues.

## Casos de uso

- Reconstruccion de latentes en experimentos de investigacion: permite decodificar latentes guardados de Wan2.2 VAE a RGB sin volver a ejecutar el muestreo de difusion de MAGI-2.
- Inspeccion visual de latentes intermedios: al cargar el componente aislado, se pueden visualizar latentes de una tuberia de difusion para depurar artefactos o validar normalizaciones.
- Pruebas de regresion deterministas: `verify.py` compara tensores y la pasada forward frente a resultados esperados, util en CI de canalizaciones de video.
- Prototipos de reconstruccion en entornos sin GPU: la carga en CPU y el tamano de 0,4 GB permiten ejecutar pruebas de humo en estaciones de trabajo modestas.
- Integracion como pieza de una tuberia mayor MAGI-2: sirve como decodificador alternativo o de referencia junto al decodificador por defecto.
- Generacion de clips cortos de prueba a partir de cinco recortes independientes, escenario usado por el autor para las comprobaciones con entradas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta validaciones deterministas de tensores y forward, y diagnosticos con cinco recortes de imagen como secuencia corta, pero no una evaluacion de calidad de movimiento ni de generacion extremo a extremo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 107 millones de parametros en float32, el peso ocupa aproximadamente 0,4 GB; la memoria adicional depende de la forma de los latentes y del numero de ventanas procesadas.
- GPU recomendadas: no disponibles; el checkpoint no requiere hardware especifico.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~1 GB de VRAM libre en float32 para latentes pequenos; no hay datos de consumo para secuencias largas.
- Despliegue: el autor solo documenta carga con PyTorch (`component.load_model`) en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este componente de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/magi-2-turbovaed-video-decoder | 107.122.892 | Latentes [B, 48, T, H, W] | magi-model-community-license (no comercial) | Hugging Face |
| sand-ai/MAGI-2-TurboVAED | No disponible | Latentes Wan2.2 VAE | magi-model-community-license | Hugging Face |
| gatilin/lance_wan22_vae | No disponible | VAE Wan2.2 (pesos identicos verificados) | No disponible | Hugging Face |
| sand-ai/MAGI-2 | No disponible | Tuberia completa de difusion | magi-model-community-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos componentes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la MAGI Model Community License limita el uso a fines no comerciales. El uso comercial, incluido el interno en organizaciones comerciales, requiere autorizacion escrita previa y separada.
- Prohibicion de entrenamiento: no se permite usar los materiales licenciados ni sus salidas para entrenar o mejorar otros modelos de IA sin autorizacion previa, salvo la excepcion de derivados no comerciales de MAGI de la Seccion V.2.
- No es un modelo autonomo: requiere latentes normalizados de Wan2.2 VAE; no incluye codificador ni genera video desde texto.
- Evaluacion incompleta: el autor no ha evaluado calidad de movimiento ni calidad generativa extremo a extremo.
- Sesgos y alucinacion: no disponibles; al ser un decodificador, los artefactos dependen de los latentes de entrada.
- Redistribucion no oficial: no cuenta con respaldo de Sand AI; la version de referencia es `sand-ai/MAGI-2-TurboVAED`.
- Idiomas y contexto: no aplican; el componente no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/magi-2-turbovaed-video-decoder
- Checkpoint origen: https://huggingface.co/sand-ai/MAGI-2-TurboVAED/blob/e71461270f40d2d3f0105961213ba959e06d668b/model.safetensors
- Release MAGI-2: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Implementacion de referencia: https://github.com/SandAI-org/MAGI-2/blob/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c/inference/model/turbo_vaed.py
- MAGI-2 difusion: https://huggingface.co/sand-ai/MAGI-2
- Decodificador por defecto: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- VAE Wan2.2: https://huggingface.co/gatilin/lance_wan22_vae
- Codec de audio EAR: https://huggingface.co/earlab/EAR_VAE
- Vision tower Qwen3.5-27B: https://huggingface.co/gatilin/qwen3-5-27b-vision-encoder
- Conditioning encoder: https://huggingface.co/Qwen/Qwen3.5-27B
