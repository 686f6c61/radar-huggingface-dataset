# AstiL/open-3d-colab-3d-to-3d

## Resumen

`AstiL/open-3d-colab-3d-to-3d` no es un modelo de IA en sentido estricto, sino un repositorio de pipelines listos para ejecutar en Google Colab para tareas de refinamiento, edición y retexturizado 3D (3D-to-3D). Lo publica el usuario AstiL en Hugging Face y agrupa cuadernos `.ipynb`, perfiles de inferencia por GPU y un script auxiliar de detección de hardware.

El repositorio integra ocho modelos de terceros de código abierto o de pesos abiertos: Hi3D v1.0, UltraShape 1.0, DetailGen3D, RL3DEdit, 3DE-Agent, VoxHammer (basado en TRELLIS-image-large de Microsoft), NANO3D y Hunyuan3D-Paint v2.1. Cada cuaderno detecta automáticamente la GPU disponible (H100, A100, G4, L4 o T4), carga el perfil de inferencia correspondiente y gestiona la autenticación con el token de Hugging Face.

Su relevancia es práctica: reduce la fricción para probar modelos 3D de distinta naturaleza (mallas, campos de densidad, Gaussian splatting, latentes 3D) en entornos gratuitos o de bajo coste, documentando qué combinaciones de modelo y GPU funcionan y con qué limitaciones de memoria. No aporta pesos propios ni arquitectura nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de pipelines; agrupa modelos 3D de terceros con arquitecturas diversas: mallas, campos de densidad, Gaussian splatting, latentes 3D) |
| Parametros totales | No disponible (depende de cada modelo upstream) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los perfiles usan fp16, bf16 y modos `--low_vram` según GPU |
| Idiomas soportados | No disponibles (tarea 3D, no textual) |
| Licencia | other (cada modelo upstream mantiene su propia licencia: MIT, CC BY-NC 4.0, Apple ML Research, Hunyuan Community, Stability AI Community, FLUX.1-Kontext-dev gated, entre otras) |
| Formato de pesos | No disponible (se descargan desde los repositorios upstream de Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no entrena ni define modelos propios. Su estructura se compone de tres elementos: cuadernos de Colab en `notebooks/` (uno por modelo), perfiles de inferencia por GPU en `configs/gpu_profiles.yaml` y `configs/profiles/<GPU>.yaml` (que fijan dtype, backend de atención, modo de offload y resolución máxima de vóxeles), y un script `scripts/gpu_selector.py` para detectar la GPU y cargar el perfil adecuado.

Los modelos integrados cubren técnicas distintas de edición y refinamiento 3D: refinamiento geométrico escalable hasta 2048³ (UltraShape 1.0), mejora de geometría por flow matching (DetailGen3D), edición de texto 3D-consistente mediante rejilla 3×3 (RL3DEdit), edición agéntica de escenas Gaussian splatting (3DE-Agent), edición nativa en latentes 3D sin entrenamiento (VoxHammer, sobre TRELLIS-image-large), edición 3D sin máscara y sin entrenamiento (NANO3D) y retexturizado PBR de mallas (Hunyuan3D-Paint v2.1). No se proporcionan detalles de datasets de entrenamiento ni de procesos de RLHF/DPO en la información disponible.

## Capacidades

- Refinamiento geométrico de mallas 3D: Hi3D v1.0 (malla gruesa + imagen a geometría de alta resolución) y UltraShape 1.0 (hasta 2048³).
- Mejora de detalle geométrico mediante flow matching: DetailGen3D.
- Edición 3D guiada por texto con consistencia multi-vista: RL3DEdit (rejilla 3×3).
- Edición agéntica de escenas 3D Gaussian Splatting: 3DE-Agent.
- Edición nativa en espacio latente 3D sin entrenamiento: VoxHammer.
- Edición 3D sin máscara y sin entrenamiento: NANO3D.
- Retexturizado PBR independiente de mallas: Hunyuan3D-Paint v2.1.
- Detección automática de GPU y carga de perfiles de inferencia por hardware.
- Autenticación con token de Hugging Face mediante `google.colab.userdata`, `/dev/shm/.env` o la variable `HF_TOKEN`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión 2D general, tool calling ni agentes conversacionales.

## Casos de uso

- Prototipado rápido de refinamiento 3D en Colab gratuito: un desarrollador puede abrir el cuaderno de Hi3D v1.0 o DetailGen3D en una T4 y obtener una malla refinada sin configurar entorno local, gracias a los perfiles fp16 y `--low_vram`.
- Evaluación comparativa de modelos 3D en una misma máquina: el repositorio permite lanzar varios cuadernos sobre la misma GPU (por ejemplo, L4) para comparar calidad de refinamiento, edición y retexturizado antes de comprometerse con un pipeline de producción.
- Edición de escenas 3D Gaussian Splatting con instrucciones en lenguaje natural: 3DE-Agent permite modificar escenas 3DGS de forma agéntica en H100, A100 o G4, útil para equipos de visión por computador que iteran sobre reconstrucciones de escenas reales.
- Retexturizado PBR de mallas para videojuegos o visualización: Hunyuan3D-Paint v2.1 en L4 (21 GB caben en 24 GB) permite regenerar texturas PBR de una malla existente sin reentrenar nada.
- Edición 3D guiada por texto en investigación académica: RL3DEdit (ECCV 2026) y NANO3D (ICLR 2026) están orientados a reproducir resultados de papers, con perfiles bf16 en A100/H100 y modos reducidos en L4.
- Refinamiento geométrico de alta resolución para impresión 3D o CAD ligero: UltraShape 1.0 con `num_latents=8192` y `chunk_size=2048` en T4 permite trabajar a resoluciones altas con memoria limitada.
- Integración en flujos de generación 3D existentes: VoxHammer, sobre TRELLIS-image-large, ofrece edición en latentes 3D sin entrenamiento adicional, adecuado para pipelines que ya usan TRELLIS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo upstream. Como referencia documentada en el repositorio, Hunyuan3D-Paint v2.1 requiere unos 21 GB y cabe en una L4 de 24 GB; NANO3D necesita 80 GB en A100 para el modo completo con editor 2D local, o 40 GB en modo pre-edited; RL3DEdit y 3DE-Agent no se recomiendan en T4.
- GPU recomendadas por modelo según la matriz del repositorio:
  - H100: todos los modelos en modo completo (Hi3D, UltraShape, DetailGen3D, RL3DEdit, 3DE-Agent, VoxHammer, NANO3D, Hunyuan3D-Paint).
  - A100: todos en modo completo salvo NANO3D, que requiere 80 GB para el modo completo o 40 GB en modo pre-edited.
  - G4: todos en modo completo.
  - L4: Hi3D, DetailGen3D, VoxHammer y Hunyuan3D-Paint en modo completo; UltraShape en estándar o `--low_vram`; RL3DEdit con offload a CPU; 3DE-Agent con backends secuenciales; NANO3D solo en modo pre-edited.
  - T4: Hi3D en fp16 + low-vram; UltraShape con `--low_vram` (`num_latents=8192`, `chunk_size=2048`); DetailGen3D en fp16; VoxHammer en fp16 + SDPA; RL3DEdit, 3DE-Agent, NANO3D y Hunyuan3D-Paint no recomendados.
- Opciones de despliegue: Google Colab con cuadernos `.ipynb`; los modelos subyacentes se ejecutan con sus propios scripts de inferencia (no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único, sino un agregador de ocho pipelines 3D de terceros; la comparativa relevante sería entre los propios modelos incluidos, para la cual el repositorio ofrece la matriz de compatibilidad por GPU ya recogida en la sección de requisitos de hardware.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: cada cuaderno descarga los pesos del repositorio upstream correspondiente, por lo que la disponibilidad y el comportamiento dependen de terceros.
- Las licencias son heterogéneas: MIT, CC BY-NC 4.0 (uso no comercial), Apple ML Research, Hunyuan Community, Stability AI Community y FLUX.1-Kontext-dev gated. Es obligatorio revisar la licencia upstream antes de cualquier uso comercial.
- RL3DEdit depende de FLUX.1-Kontext-dev, con licencia gated que requiere aceptación previa en Hugging Face.
- Varios modelos no son viables en T4 (RL3DEdit, 3DE-Agent, NANO3D, Hunyuan3D-Paint) o requieren modos reducidos con posible pérdida de calidad (UltraShape `--low_vram`, NANO3D pre-edited).
- NANO3D en modo completo exige 80 GB de VRAM en A100, lo que restringe su uso a hardware de gama alta.
- No se documentan sesgos, tasas de alucinación ni evaluación cuantitativa de calidad; al tratarse de modelos 3D, los riesgos se refieren a artefactos geométricos y de textura, no a sesgos textuales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por la comunidad.
- No se especifican versiones de dependencias ni requisitos de Python/CUDA más allá de los perfiles por GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AstiL/open-3d-colab-3d-to-3d
- Hi3D v1.0: https://huggingface.co/hi3d-official/Hi3Dv1.0
- UltraShape 1.0: https://huggingface.co/infinith/UltraShape
- DetailGen3D: https://huggingface.co/VAST-AI/DetailGen3D
- RL3DEdit: https://huggingface.co/exander/RL3DEdit
- 3DE-Agent: https://huggingface.co/mutou0308/3DE-Agent_REFINER
- VoxHammer (TRELLIS-image-large): https://huggingface.co/microsoft/TRELLIS-image-large
- NANO3D: https://huggingface.co/yejunliang23/Nano3D-Edit-100k
- Hunyuan3D-Paint v2.1: https://huggingface.co/tencent/Hunyuan3D-2.1
