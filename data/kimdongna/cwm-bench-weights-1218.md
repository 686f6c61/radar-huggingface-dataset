# Kimdongna/cwm-bench-weights-1218

## Resumen

El repositorio `Kimdongna/cwm-bench-weights-1218`, publicado por el usuario Kimdongna, no es un modelo de lenguaje en sentido estricto, sino una coleccion empaquetada de pesos y artefactos de evaluacion (benchmark) para un pipeline de generacion de video denominado CWM. Incluye tres modelos de scoring (DINOv2 Large, SigLIP SO400M y VGG16 para LPIPS), dos adaptadores LoRA de modelos de video (WorldRender y DMAD MiniMax H3) y una rueda precompilada de FlashAttention 2.8.3, todo distribuido en un unico repositorio de 11,1 GB con pesos en formato safetensors y `.pth`.

El interes practico del repositorio es la reproducibilidad: agrupa en un solo lugar los ficheros sin modificar de fuentes upstream dispares, con un manifiesto `SHA256SUMS` para verificar la integridad de los diez ficheros. No se trata de un modelo entrenado por el autor ni de un checkpoint listo para inferencia generativa, sino de un conjunto de dependencias de evaluacion y adaptadores. La licencia es `multiple-upstream-licenses`: cada fichero conserva los terminos de su proyecto original, incluida la MiniMax H3 Community License Agreement para los dos LoRA.

No se dispone de informacion sobre arquitectura propia, numero de parametros del conjunto, contexto, idiomas soportados ni capacidades generativas del repositorio como entidad unica; los datos disponibles se limitan a la composicion del paquete y a las fuentes upstream citadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de artefactos heterogeneos: vision encoders, adaptadores LoRA y binario CUDA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | multiple-upstream-licenses (cada fichero bajo su licencia original; MiniMax H3 Community License Agreement para los LoRA) |
| Formato de pesos | safetensors, `.pth` (PyTorch), rueda `.whl` (FlashAttention) |
| Tamano del repositorio | 11,1 GB |
| Numero de ficheros | 10 |
| Verificacion de integridad | `SHA256SUMS` incluido |
| Entorno objetivo de la rueda | Linux x86-64, CPython 3.12, CUDA 12, PyTorch 2.8, ABI C++11 |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia ni un proceso de entrenamiento. Se compone de artefactos de terceros sin modificar, agrupados para facilitar la ejecucion de un benchmark de generacion de video:

- **Modelos de scoring**: DINOv2 Large (encoder de vision auto-supervisado de Meta), SigLIP SO400M patch14-384 (encoder vision-lenguaje de Google) y VGG16 de Torchvision, usado para calcular LPIPS.
- **Adaptadores LoRA**: el task adapter de WorldRender (TencentARC) y el adaptador de cuatro pasos DMAD MiniMax H3 (ZhengmingYu), ambos bajo la MiniMax H3 Community License Agreement.
- **Binario**: FlashAttention 2.8.3 precompilado para Linux x86-64 con CPython 3.12, CUDA 12 y PyTorch 2.8.

No hay informacion sobre tokens de entrenamiento, composicion de datasets, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas atribuibles al autor del repositorio. La unica innovacion operativa es el empaquetado reproducible con verificacion criptografica mediante `sha256sum -c SHA256SUMS`.

## Capacidades

- Almacenamiento y distribucion de pesos de modelos de scoring de vision (DINOv2 Large, SigLIP SO400M, VGG16).
- Suministro de adaptadores LoRA para modelos de video (WorldRender y DMAD MiniMax H3).
- Distribucion de una rueda precompilada de FlashAttention 2.8.3 para acelerar atencion en CUDA 12.
- Verificacion de integridad de los diez ficheros mediante `SHA256SUMS`.
- Descarga sin autenticacion desde Hugging Face.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue, vision conversacional ni modo de razonamiento.

## Casos de uso

- **Reproduccion de benchmarks de generacion de video**: el repositorio agrupa los tres modelos de scoring necesarios para calcular metricas perceptuales (LPIPS con VGG16, similitud semantica con DINOv2 y SigLIP) sobre videos generados, evitando descargar cada dependencia por separado.
- **Evaluacion de adaptadores de video**: los LoRA de WorldRender y DMAD MiniMax H3 permiten reproducir experimentos de adaptacion de modelos de video en cuatro pasos, siempre que se cumplan las restricciones territoriales de la licencia MiniMax H3.
- **Pipelines de evaluacion en entornos aislados**: el manifiesto `SHA256SUMS` y la descarga sin autenticacion facilitan la integracion en entornos CI/CD con verificacion de integridad antes de ejecutar inferencia.
- **Despliegue de FlashAttention en CUDA 12**: la rueda precompilada evita compilar FlashAttention desde fuente en entornos Linux x86-64 con CPython 3.12 y PyTorch 2.8, reduciendo el tiempo de puesta en marcha.
- **Investigacion comparativa de metricas perceptuales**: al incluir DINOv2, SigLIP y VGG16 en un mismo paquete, se simplifica la comparacion de metricas de similitud visual sobre un mismo conjunto de videos.
- **Auditoria de licencias upstream**: el README enlaza los commits exactos de cada fuente, lo que permite trazar la procedencia de cada fichero y revisar los terminos aplicables antes de su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta metricas propias; su proposito es precisamente servir de infraestructura para calcular benchmarks de terceros.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma agregada. El repositorio pesa 11,1 GB, pero corresponde a la suma de pesos de varios modelos que no se cargan simultaneamente necesariamente.
- **GPU recomendadas**: no disponibles en la informacion proporcionada. La rueda de FlashAttention requiere CUDA 12, lo que implica GPU NVIDIA compatible con CUDA 12.
- **Compatibilidad con GPU de consumo**: no disponible; depende del modelo de video concreto al que se apliquen los adaptadores LoRA.
- **Opciones de despliegue**: no se documentan frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI). El unico componente de despliegue explicito es la rueda de FlashAttention para PyTorch 2.8.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es una coleccion de artefactos de evaluacion y adaptadores, no un modelo comparable con alternativas de la misma categoria. Los componentes individuales (DINOv2 Large, SigLIP SO400M, VGG16) tienen sus propios repositorios upstream, pero no se proporcionan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- **No es un modelo generativo**: no debe esperarse inferencia de texto, codigo ni conversacion; es un paquete de pesos de scoring y adaptadores.
- **Licencias multiples y restrictivas**: cada fichero conserva su licencia original. Los dos LoRA estan sujetos a la MiniMax H3 Community License Agreement, que incluye restricciones territoriales y una politica de uso aceptable. Es obligatorio revisar los terminos antes de cualquier uso comercial.
- **Acceso upstream con gating**: el repositorio original de WorldRender usa acceso restringido; este paquete no concede derechos nuevos sobre esos ficheros.
- **Rueda dependiente de entorno**: la rueda de FlashAttention solo es valida para Linux x86-64, CPython 3.12, CUDA 12, PyTorch 2.8 y ABI C++11; en otros entornos habra que compilar desde fuente.
- **Sin datos de sesgo ni alucinacion**: al no ser un modelo de lenguaje, no aplican las advertencias habituales de sesgo o alucinacion, pero tampoco hay evaluaciones de robustez de los adaptadores.
- **Repositorio con cero descargas y cero likes**: no hay evidencia de uso comunitario ni de validacion externa del empaquetado.
- **Fecha de creacion futura en los metadatos**: el registro indica creacion el 2026-12-18, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kimdongna/cwm-bench-weights-1218
- Terminos y fuentes originales (seccion del README): https://huggingface.co/Kimdongna/cwm-bench-weights-1218/blob/main/README.md#original-sources-and-terms
- WorldRender task adapter (TencentARC): https://huggingface.co/TencentARC/WorldRender/tree/51018f766ac07192fcc93ae057c4441e8c6383f6
- DMAD MiniMax H3 four-step adapter (ZhengmingYu): https://huggingface.co/ZhengmingYu/DMAD/tree/17c0d9cf1f271105d0a9b91551ebef44d5837a8a/minimax_h3
- DINOv2 Large (facebook): https://huggingface.co/facebook/dinov2-large/tree/47b73eefe95e8d44ec3623f8890bd894b6ea2d6c
- SigLIP SO400M (google): https://huggingface.co/google/siglip-so400m-patch14-384/tree/9fdffc58afc957d1a03a25b10dba0329ab15c2a3
- Torchvision VGG16 (LPIPS): https://download.pytorch.org/models/vgg16-397923af.pth
- Terminos de modelos de Torchvision: https://pytorch.org/vision/stable/models.html
- FlashAttention 2.8.3 release: https://github.com/Dao-AILab/flash-attention/releases/tag/v2.8.3
- Licencia de FlashAttention: https://github.com/Dao-AILab/flash-attention/blob/v2.8.3/LICENSE
