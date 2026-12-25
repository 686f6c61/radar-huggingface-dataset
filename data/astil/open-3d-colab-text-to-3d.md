# AstiL/open-3d-colab-text-to-3d

## Resumen

`AstiL/open-3d-colab-text-to-3d` no es un modelo generativo propiamente dicho, sino un repositorio de notebooks de Google Colab, perfiles de configuración por GPU y scripts CLI para ejecutar modelos open-weight de text-to-3D publicados a fecha de diciembre de 2026. Lo desarrolla el usuario AstiL y se distribuye en Hugging Face con la etiqueta de pipeline `text-to-3d`.

El repositorio agrupa cuatro flujos de trabajo: BLIP-3D, Microsoft TRELLIS v1 (variante text-xlarge), ShapeLLM-Omni (MLLM text-to-3D) y un pipeline en dos etapas que combina un modelo text-to-image (por ejemplo FLUX) con TRELLIS.2-4B para image-to-3D. Cada flujo incluye detección automática de GPU (H100, A100, G4, L4, T4) y perfiles de inferencia con dtype, backend de atención, modo de offload y resolución máxima de vóxeles.

Su relevancia es práctica: reduce el trabajo de ingeniería necesario para levantar generación 3D open-weight en entornos Colab con GPU variada, documentando qué combinación de modelo y hardware funciona en modo completo, híbrido o con offload. El repositorio no publica pesos propios; descarga los de los repositorios upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de pipelines); los modelos subyacentes son de generación 3D: BLIP-3D, TRELLIS v1 text-xlarge, ShapeLLM-Omni (base Qwen2.5-VL-7B) y TRELLIS.2-4B |
| Parametros totales | No disponible (depende del modelo upstream seleccionado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, bf16, 8-bit y offload (según perfil de GPU) |
| Idiomas soportados | No disponible |
| Licencia | other (cada notebook hereda la licencia del modelo upstream: MIT, CC BY-NC 4.0, Apache-2.0 base, entre otras) |
| Formato de pesos | No disponible en el repositorio; los pesos se descargan de los repos upstream (safetensors y formatos propios de cada modelo) |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitecturas propias. Su estructura se compone de tres elementos: `notebooks/` con cuadernos `.ipynb` listos para ejecutar en Colab, `configs/gpu_profiles.yaml` y `configs/profiles/<GPU>.yaml` con perfiles de inferencia por GPU (dtype, backend de atención, modo de offload y resolución máxima de vóxeles), y `scripts/gpu_selector.py`, un helper en Python para detectar la GPU y cargar el perfil correspondiente.

La autenticación con Hugging Face se gestiona mediante `google.colab.userdata`, `/dev/shm/.env` o la variable `HF_TOKEN`. La matriz de compatibilidad documentada indica: BLIP-3D (CC BY-NC 4.0) con resolución completa 1024³ en H100, 512³/1024³ en A100, modo híbrido 512³ en L4 y offload con SDPA en T4 High-RAM; TRELLIS v1 text-xlarge (MIT) con soporte completo en H100, A100, G4 y L4, y SDPA + fp16 en T4; ShapeLLM-Omni con bf16 completo en H100, A100, G4 y L4, y fp16 + 8-bit/offload en T4; y el pipeline en dos etapas FLUX → TRELLIS.2-4B con 1536³ en H100, 1024³ en A100, descarga secuencial en L4 (512³/1024³) y recomendación de usar TripoSR/SPAR3D como etapa 2 en T4.

## Capacidades

- Generación de malla 3D a partir de texto mediante BLIP-3D, TRELLIS v1 y ShapeLLM-Omni.
- Pipeline en dos etapas text-to-image → image-to-3D (FLUX u otro T2I combinado con TRELLIS.2-4B).
- Detección automática de GPU (H100, A100, G4, L4, T4) y carga del perfil de inferencia adecuado.
- Selección de dtype (fp16, bf16), backend de atención (SDPA) y modo de offload según memoria disponible.
- Configuración de resolución máxima de vóxeles por perfil (512³, 1024³, 1536³).
- Autenticación con Hugging Face mediante `google.colab.userdata`, `/dev/shm/.env` o `HF_TOKEN`.
- Ejecución desde CLI mediante los scripts incluidos.
- No se documentan capacidades de tool calling, agentes, visión ni audio en el repositorio.

## Casos de uso

- Prototipado rápido de text-to-3D en Colab: un investigador puede abrir el notebook de TRELLIS v1 y obtener una malla 3D sin configurar manualmente dependencias ni elegir dtype, ya que el notebook detecta la GPU y aplica el perfil correspondiente.
- Evaluación comparativa de modelos 3D open-weight: la matriz de compatibilidad permite ejecutar BLIP-3D, TRELLIS v1 y ShapeLLM-Omni sobre la misma GPU y comparar calidad y tiempos con resoluciones controladas (512³, 1024³).
- Generación de assets 3D para prototipos de videojuegos o AR: el pipeline en dos etapas FLUX → TRELLIS.2-4B permite partir de una imagen de referencia generada por un T2I y obtener una malla a 1024³ o 1536³ en A100/H100.
- Despliegue en GPUs de gama media (L4): los perfiles híbridos y secuenciales permiten ejecutar BLIP-3D a 512³ y TRELLIS.2-4B con descarga secuencial de etapas, útil en entornos cloud con presupuesto limitado.
- Ejecución en T4 con memoria reducida: los modos offload + SDPA de BLIP-3D y fp16 + 8-bit/offload de ShapeLLM-Omni permiten probar los modelos en instancias Colab gratuitas o de bajo coste.
- Integración en pipelines CLI reproducibles: `scripts/gpu_selector.py` y los YAML de perfiles permiten incorporar la selección de configuración a flujos automatizados fuera de Colab.
- Docencia y formación: los notebooks sirven como material didáctico para explicar diferencias entre modelos 3D open-weight y estrategias de optimización de memoria (dtype, offload, SDPA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los perfiles documentan compatibilidad cualitativa (Full, Hybrid, Offload) por GPU y resolución de vóxeles.
- GPU recomendadas: H100 (resolución completa 1024³/1536³), A100 (512³/1024³), G4 (completo en TRELLIS v1 y ShapeLLM-Omni), L4 (híbrido 512³ en BLIP-3D, secuencial en pipeline de dos etapas), T4 High-RAM (offload + SDPA en BLIP-3D, fp16 + 8-bit/offload en ShapeLLM-Omni).
- Cabe en GPU consumer: no se documenta soporte para GPUs consumer en la información disponible; los perfiles cubren GPUs de datacenter y cloud (H100, A100, G4, L4, T4).
- Opciones de despliegue: Google Colab (notebooks `.ipynb`), CLI mediante los scripts incluidos, configuración vía YAML (`configs/gpu_profiles.yaml` y `configs/profiles/<GPU>.yaml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | AstiL/open-3d-colab-text-to-3d | Repositorio upstream BLIP-3D (`weikaih/BLIP-3D`) | Repositorio upstream TRELLIS v1 (`microsoft/TRELLIS-text-xlarge`) | Repositorio upstream TRELLIS.2-4B (`microsoft/TRELLIS.2-4B`) |
|---|---|---|---|---|
| Tipo | Pipelines y notebooks Colab | Modelo text-to-3D | Modelo text-to-3D | Modelo image-to-3D (etapa 2) |
| Parametros | No aplica | No disponible | No disponible | 4B (según nombre del repo) |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Licencia | other (hereda upstream) | CC BY-NC 4.0 | MIT | MIT |
| Disponibilidad | Hugging Face (0 descargas, 0 likes en el momento de la ficha) | Hugging Face | Hugging Face | Hugging Face |
| Rendimiento | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: la calidad y el comportamiento dependen íntegramente de los modelos upstream descargados.
- Las licencias son heterogéneas: BLIP-3D es CC BY-NC 4.0 (no comercial), TRELLIS v1 y TRELLIS.2-4B son MIT, ShapeLLM-Omni usa una licencia de investigación con base Apache-2.0 (Qwen2.5-VL-7B). Es obligatorio revisar la licencia upstream antes de cualquier uso comercial.
- El campo de licencia del repositorio es `other`, lo que no aclara por sí solo los términos aplicables a cada flujo.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de calidad de las mallas generadas.
- No se especifican idiomas soportados ni longitud de contexto; el repositorio no publica métricas de benchmarks.
- El número de descargas y likes es 0 en el momento de la ficha, lo que indica un proyecto recién publicado sin validación comunitaria.
- El pipeline en dos etapas en T4 requiere sustituir TRELLIS.2 por TripoSR o SPAR3D como etapa 2, lo que cambia la calidad y el comportamiento esperado respecto al flujo completo.
- La fecha de creación indicada (2026-12-25) y la referencia a "modelos más recientes a diciembre de 2026" deben contrastarse con el estado real de los repos upstream antes de confiar en la matriz de compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AstiL/open-3d-colab-text-to-3d
- Upstream BLIP-3D: https://huggingface.co/weikaih/BLIP-3D
- Upstream Microsoft TRELLIS v1 (text-xlarge): https://huggingface.co/microsoft/TRELLIS-text-xlarge
- Upstream ShapeLLM-Omni (3DVQVAE): https://huggingface.co/yejunliang23/3DVQVAE
- Upstream Microsoft TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
