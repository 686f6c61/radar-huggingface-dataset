# AstiL/open-3d-colab-image-text-to-3d

## Resumen

AstiL/open-3d-colab-image-text-to-3d no es un modelo de pesos en si, sino un repositorio de notebooks de Google Colab y perfiles de GPU listos para ejecutar pipelines de generacion 3D multimodal (imagen+texto a 3D) sobre modelos open-weight de terceros. El autor, AstiL, empaqueta tres pipelines: BLIP-3D (texto, imagen y multivista), ShapeLLM-Omni (MLLM con texto, imagen y 3D intercalados) y Hunyuan3D-Omni (generacion 3D condicionada por imagen con control de bbox, pose, nube de puntos y voxel).

El valor del repositorio es de infraestructura y reproducibilidad: incluye deteccion automatica de GPU (H100, A100, G4, L4 y T4), perfiles YAML por GPU con dtype, backend de atencion, modo de offload y resolucion maxima de voxel, un script `gpu_selector.py` y autenticacion con token de Hugging Face. El repositorio no publica pesos propios ni metricas de rendimiento; los pesos se descargan de los repositorios upstream de cada modelo.

Es relevante porque reduce la friccion para probar generacion 3D multimodal en hardware gratuito o de bajo coste (T4, L4) y documenta explicitamente que combinaciones de modelo y GPU funcionan con precision completa, precision reducida u offload. La licencia del repositorio es "other" y cada pipeline hereda la licencia de su modelo upstream, por lo que el uso comercial requiere revision caso por caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de notebooks y perfiles para pipelines 3D multimodales de terceros: BLIP-3D, ShapeLLM-Omni, Hunyuan3D-Omni) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los perfiles usan bf16, fp16 y offload segun GPU) |
| Idiomas soportados | No disponible |
| Licencia | other (cada pipeline hereda la licencia upstream: CC BY-NC 4.0 para BLIP-3D, Research/Apache-2.0 base para ShapeLLM-Omni, Tencent Hunyuan Community License para Hunyuan3D-Omni) |
| Formato de pesos | No disponible (los pesos se descargan de los repositorios upstream de Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos ni define una arquitectura propia. Su contenido son notebooks `.ipynb` de Colab con deteccion automatica de GPU, perfiles de inferencia por GPU en `configs/gpu_profiles.yaml` y `configs/profiles/<GPU>.yaml` (dtype, backend de atencion, modo de offload, resolucion maxima de voxel), y un helper `scripts/gpu_selector.py` para deteccion de GPU y carga de perfiles. La autenticacion con Hugging Face se resuelve via `google.colab.userdata`, `/dev/shm/.env` o la variable `HF_TOKEN`.

Los tres pipelines empaquetados corresponden a arquitecturas distintas: BLIP-3D para generacion 3D unificada a partir de texto, imagen y vistas multiples; ShapeLLM-Omni como MLLM con entradas intercaladas de texto, imagen y 3D; y Hunyuan3D-Omni para generacion 3D condicionada por imagen con controles adicionales de bbox, pose, nube de puntos y voxel. No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla de la integracion de FlashVDM en Hunyuan3D-Omni y el uso de offload y SDPA en T4.

## Capacidades

- Generacion 3D multimodal a partir de texto, imagen y vistas multiples (BLIP-3D).
- Razonamiento multimodal con entradas intercaladas de texto, imagen y 3D mediante un MLLM (ShapeLLM-Omni).
- Generacion 3D condicionada por imagen con control adicional de bounding box, pose, nube de puntos y voxel (Hunyuan3D-Omni).
- Ejecucion en multiples GPUs de Colab con deteccion automatica: H100, A100, G4, L4 y T4.
- Perfiles de inferencia por GPU con dtype, backend de atencion, modo de offload y resolucion maxima de voxel.
- Autenticacion con Hugging Face mediante `google.colab.userdata`, `/dev/shm/.env` o `HF_TOKEN`.
- Soporte de FlashVDM en Hunyuan3D-Omni para acelerar la inferencia.
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni vision general fuera del ambito 3D.

## Casos de uso

- Prototipado rapido de generacion 3D en Colab gratuito: los notebooks detectan automaticamente la GPU asignada (T4 o L4 en planes gratuitos) y aplican el perfil correspondiente con fp16 y offload, permitiendo probar BLIP-3D, ShapeLLM-Omni o Hunyuan3D-Omni sin configurar el entorno manualmente.
- Generacion de assets 3D a partir de una imagen de producto: Hunyuan3D-Omni acepta una imagen y controles de bbox o pose para producir una malla 3D alineada con la orientacion y escala deseadas, util en catalogos de e-commerce o previsualizacion de producto.
- Reconstruccion 3D controlada por nube de puntos o voxel: Hunyuan3D-Omni permite condicionar la generacion con una nube de puntos o un voxel grid, adecuado para escaneos parciales o bocetos volumetricos en flujos de diseno industrial.
- Generacion 3D desde texto y vistas multiples: BLIP-3D unifica entradas de texto, imagen y multivista, lo que sirve para crear variaciones de un objeto 3D a partir de una descripcion textual y varias fotografias de referencia.
- Razonamiento multimodal sobre escenas 3D: ShapeLLM-Omni, como MLLM con entradas intercaladas de texto, imagen y 3D, permite plantear preguntas sobre una escena o un objeto 3D junto con imagenes y texto en un mismo prompt.
- Evaluacion comparativa de pipelines 3D en distintas GPUs: los perfiles YAML por GPU permiten reproducir la misma generacion en H100, A100, G4, L4 y T4 para medir el impacto de dtype, offload y backend de atencion en la calidad y el tiempo de inferencia.
- Integracion en flujos de investigacion reproducible: el helper `gpu_selector.py` y los perfiles YAML facilitan versionar la configuracion de inferencia por hardware en proyectos academicos que comparan modelos 3D open-weight.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica cifras de VRAM; solo indica el modo de ejecucion por GPU (Full, Hybrid, Offload + SDPA, fp16 + offload, fp16 + FlashVDM).
- GPU recomendadas segun la matriz del repositorio:
  - H100: ejecucion Full en los tres pipelines (BLIP-3D, ShapeLLM-Omni y Hunyuan3D-Omni con FlashVDM).
  - A100: ejecucion Full en los tres pipelines (ShapeLLM-Omni en bf16, Hunyuan3D-Omni con FlashVDM).
  - G4: ejecucion Full en los tres pipelines (ShapeLLM-Omni en bf16, Hunyuan3D-Omni con FlashVDM).
  - L4: BLIP-3D en modo Hybrid, ShapeLLM-Omni en bf16, Hunyuan3D-Omni con FlashVDM.
  - T4: BLIP-3D con Offload + SDPA, ShapeLLM-Omni con fp16 + offload, Hunyuan3D-Omni con fp16 + FlashVDM.
- Cabe en GPU consumer: no disponible. La matriz solo cubre GPUs de Colab (H100, A100, G4, L4, T4) y no menciona RTX 4090 ni otras consumer.
- Opciones de despliegue: Google Colab con notebooks `.ipynb` y perfiles YAML por GPU; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Modelos incluidos | GPUs soportadas | Licencia | Pesos propios |
|---|---|---|---|---|---|
| AstiL/open-3d-colab-image-text-to-3d | Notebooks y perfiles de Colab | BLIP-3D, ShapeLLM-Omni, Hunyuan3D-Omni | H100, A100, G4, L4, T4 | other (upstream por pipeline) | No |
| weikaih/BLIP-3D | Modelo 3D multimodal | BLIP-3D | No disponible | CC BY-NC 4.0 | Si |
| tencent/Hunyuan3D-Omni | Modelo 3D condicionado por imagen | Hunyuan3D-Omni | No disponible | Tencent Hunyuan Community License | Si |
| yejunliang23/3DVQVAE | MLLM 3D (base de ShapeLLM-Omni) | ShapeLLM-Omni / 3DVQVAE | No disponible | Research / Apache-2.0 base | Si |

La comparativa se limita a los repositorios upstream citados en la model card; no se dispone de datos de parametros, contexto ni rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: su funcion es orquestar notebooks y perfiles de GPU, por lo que cualquier evaluacion de calidad debe hacerse sobre los modelos upstream.
- Licencias heterogeneas: BLIP-3D usa CC BY-NC 4.0 (no comercial), ShapeLLM-Omni se distribuye como Research / Apache-2.0 base y Hunyuan3D-Omni bajo Tencent Hunyuan Community License. El uso comercial exige revisar cada licencia upstream por separado.
- La licencia del repositorio figura como "other" sin texto adicional en la informacion disponible.
- No se publican datos de sesgos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados.
- No se documentan cifras de VRAM, latencia ni throughput; los modos de ejecucion por GPU (Full, Hybrid, Offload) son indicativos y no cuantitativos.
- La matriz de compatibilidad cubre exclusivamente GPUs de Colab (H100, A100, G4, L4, T4); no hay informacion sobre GPUs consumer ni sobre despliegue fuera de Colab.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre mantenimiento o soporte.
- La fecha de creacion y actualizacion registrada es 2026-12-25, posterior a la fecha habitual de consulta; conviene verificar la vigencia del contenido antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AstiL/open-3d-colab-image-text-to-3d
- BLIP-3D (upstream): https://huggingface.co/weikaih/BLIP-3D
- ShapeLLM-Omni / 3DVQVAE (upstream): https://huggingface.co/yejunliang23/3DVQVAE
- Hunyuan3D-Omni (upstream): https://huggingface.co/tencent/Hunyuan3D-Omni
