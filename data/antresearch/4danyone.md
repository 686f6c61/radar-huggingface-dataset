# AntResearch/4DAnyone

## Resumen

4DAnyone es un modelo de generación de vídeo multivista desarrollado por AntResearch (Ant Group) que convierte un vídeo monocular casual —capturado con un móvil, sin estudio ni multicámara— en vídeos desde múltiples puntos de vista. El objetivo final es habilitar la reconstrucción 4D de personas mediante Gaussian Splatting (4DGS), de modo que un usuario pueda obtener un avatar humano animable y renderizable desde cualquier ángulo a partir de una única grabación.

El modelo se publica como un pipeline de vídeo-a-vídeo que integra varios componentes: un modelo de difusión de vídeo (derivado de Wan2.2, con VAE y LoRA Turbo de rango 64 en fp16), un estimador de pose y forma corporal (GVHMR con SMPL-X), detectores de persona (YOLOv8x, ViTPose-H) y una red perceptual VGG-19 para pérdidas de evaluación. El repositorio ocupa 33,1 GB e incluye pesos en safetensors, checkpoints de reconstrucción 4DGS de ejemplo y 20 vídeos de muestra de 121 fotogramas.

Es relevante porque ataca un problema clásico de la captura volumétrica: la dependencia de configuraciones multicámara costosas. Al permitir la reconstrucción 4D desde vídeo monocular casual, abre la puerta a aplicaciones de creación de contenido, telepresencia y avatares a escala de consumidor. La información disponible no detalla el número de parámetros del modelo principal ni la longitud de contexto, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (base Wan2.2) con VAE y LoRA Turbo; pipeline auxiliar con GVHMR, SMPL-X, YOLOv8x y ViTPose-H |
| Parametros totales | no disponible (el repo incluye un LoRA de rango 64 en fp16 y un checkpoint base Wan2.2 TI2V 5B Turbo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa vídeos de 121 fotogramas en los ejemplos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16/safetensors; no se documentan variantes GGUF o int8) |
| Idiomas soportados | no disponible (modelo de vídeo, no lingüístico) |
| Licencia | other / multiple-licenses (licencia específica por asset, ver LICENSE.md) |
| Formato de pesos | safetensors, .pth, .pt, .ckpt, .npz |

## Arquitectura y entrenamiento

4DAnyone no es un único transformer monolítico, sino un sistema compuesto. El núcleo generativo es un modelo de difusión de vídeo construido sobre Wan2.2 (variante TI2V de 5B parámetros con LoRA Turbo de rango 64 en fp16), que sintetiza las vistas novedosas a partir del vídeo de entrada y de la información de pose. La canalización incorpora un VAE (Wan2.2_VAE.pth) para codificar y decodificar vídeo, y un módulo de contexto de prompt (prompt_context.safetensors) que condiciona la generación.

Para anclar la geometría humana, el pipeline usa GVHMR (checkpoint siga24 y epoch=10-step=25000) junto con ViTPose-H y YOLOv8x para detección y seguimiento de pose, y una conversión SMPL-X a un esqueleto de 70 articulaciones (smplx_to_goliath70.pt). La reconstrucción 4D final se realiza con Gaussian Splatting sobre los vídeos multivista generados, y el repo incluye seis modelos 4DGS preentrenados de ejemplo en formato .npz. Para evaluación perceptual se emplea VGG-19 (imagenet-vgg-verydeep-19-conv). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al tratarse de un modelo generativo de vídeo, el ajuste fino se orienta a la consistencia multivista y a la fidelidad de reconstrucción más que a preferencias humanas.

## Capacidades

- Generación de vídeo multivista a partir de un vídeo monocular de entrada.
- Reconstrucción 4D de personas (avatar animable) mediante 4D Gaussian Splatting.
- Novel view synthesis: renderizado de la persona desde ángulos no observados en la grabación original.
- Estimación de pose y forma corporal (SMPL-X) integrada en el pipeline.
- Detección y seguimiento de personas (YOLOv8x, ViTPose-H).
- Conversión de vídeo-a-vídeo con condicionamiento por prompt.
- Producción de mallas/representaciones 4DGS exportables (.npz) para renderizado posterior.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Creación de avatares 4D para contenido digital: a partir de un vídeo grabado con un móvil, el pipeline genera vistas múltiples y reconstruye un avatar 4DGS que puede renderizarse desde cualquier cámara en motores de juego o vídeo.
- Telepresencia y realidad virtual: el avatar 4D reconstruido permite representar a una persona en entornos inmersivos con libertad de punto de vista, sin necesidad de estudios multicámara.
- Postproducción audiovisual: inserción de actores en escenas con cámara virtual libre, usando la reconstrucción 4D para generar tomas imposibles de rodar físicamente.
- Efectos visuales y dobles digitales: generación de un gemelo digital animable a partir de metraje existente, útil para VFX y sustitución de actores.
- Investigación en visión por computador: banco de pruebas para métodos de reconstrucción 4D y síntesis de vistas novedosas, con los seis modelos 4DGS de ejemplo incluidos en el repo.
- Demo interactiva y prototipado: los 20 vídeos de muestra de 121 fotogramas permiten validar el pipeline de extremo a extremo antes de integrarlo en producción.
- Educación y divulgación: creación de material didáctico con reconstrucciones 4D de movimiento humano a partir de grabaciones sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de 33,1 GB y el uso de un modelo de difusión de vídeo de base 5B con VAE y componentes auxiliares sugieren requisitos elevados (previsiblemente en el rango de 16-24 GB o superior para fp16, aunque no se confirma en la información).
- GPU recomendadas: no disponible; por el tamaño del pipeline se esperarían GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090), sin confirmación oficial.
- ¿Cabe en consumer GPU?: no disponible con certeza; probablemente solo en GPUs de 24 GB o más, sujeto a verificación.
- Opciones de despliegue: el repo incluye código en GitHub (ant-research/4DAnyone); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4DAnyone | Difusión de vídeo + 4DGS | Vídeo monocular | Vídeo multivista + 4DGS | multiple-licenses | Hugging Face + GitHub |
| GVHMR (componente) | Estimación de pose humana | Vídeo | Pose SMPL-X | no disponible | Integrado en el pipeline |
| Wan2.2 (base) | Difusión de vídeo | Texto/imagen/vídeo | Vídeo | no disponible | Usado como backbone |

No se dispone de datos de benchmarks ni de una comparativa cuantitativa con alternativas de reconstrucción 4D monocular en la información proporcionada; la comparación se limita a la naturaleza de cada componente.

## Limitaciones y advertencias

- La licencia es "other / multiple-licenses" y específica por asset; es imprescindible revisar LICENSE.md y la carpeta licenses/ antes de cualquier uso comercial, ya que los términos pueden variar entre componentes (Wan2.2, GVHMR, VGG-19, etc.).
- El modelo depende de vídeo monocular casual; la calidad de la reconstrucción 4D estará limitada por oclusiones, movimiento rápido y condiciones de iluminación del metraje original.
- Riesgo de artefactos y alucinación visual en vistas no observadas: la difusión puede generar detalles plausibles pero incorrectos en ángulos sin información.
- No se documentan sesgos demográficos ni de otro tipo; al operar sobre personas reales, existe riesgo de sesgo en la reconstrucción según complexión, ropa o tono de piel.
- Requisitos computacionales elevados (repo de 33,1 GB, difusión de vídeo de base 5B), lo que limita su despliegue en entornos con recursos modestos.
- No hay información sobre idiomas, contexto ni soporte multilingüe (no aplica a un modelo de vídeo, pero conviene señalarlo).
- El pipeline integra múltiples dependencias (YOLOv8x, ViTPose, GVHMR, VGG-19) con sus propias licencias, lo que añade complejidad legal para producción.
- No se han publicado benchmarks en la información disponible, por lo que no es posible validar cuantitativamente su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AntResearch/4DAnyone
- Página del proyecto: https://4danyone.github.io/
- Paper (arXiv): https://arxiv.org/abs/2608.20335
- Código (GitHub): https://github.com/ant-research/4DAnyone
- Licencia: https://huggingface.co/AntResearch/4DAnyone/blob/main/LICENSE.md
