# HorizonRobotics/HWM-0-DexJoCo

## Resumen

HWM-0 DexJoCo es un conjunto de pesos de política (policy weights) del modelo HWM-0, publicado por HorizonRobotics, orientado a la evaluación de robótica simulada en el entorno DexJoCo con perfiles de robot de brazo derecho y bimanual. El repositorio incluye el transformer HWM-0 en formato Safetensors junto con el codificador de texto congelado (frozen text encoder), el VAE de vídeo congelado y los ajustes de scheduler y processor, todo ello empaquetado según la estructura del pipeline HWM-0 descrita en `model_index.json`.

El modelo se distribuye con la librería `hwm` y la etiqueta de pipeline `robotics`, lo que indica que no es un modelo de lenguaje generalista sino un componente de un pipeline de robótica que combina representaciones de texto y vídeo con un transformer de política. El tamaño del repositorio es de 27,4 GB, coherente con la presencia conjunta de transformer, text encoder y VAE de vídeo en precisión completa.

La relevancia de esta ficha es principalmente documental: se trata de un snapshot recién publicado (creado el 16 de diciembre de 2026 y actualizado el 23 de diciembre de 2026) con solo 24 descargas y 0 likes, y cuya model card no aporta datos de arquitectura, entrenamiento, licencia ni benchmarks. Por tanto, la mayoría de especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HWM-0 (componente de política) acompañado de text encoder congelado y VAE de vídeo congelado; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en Safetensors; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (con verificación mediante `SHA256SUMS`) |

## Arquitectura y entrenamiento

La información disponible indica que el snapshot contiene el transformer HWM-0 en Safetensors, un codificador de texto congelado, un VAE de vídeo congelado, y los ajustes de scheduler y processor. El archivo `model_index.json` enumera los componentes del pipeline HWM-0, lo que sugiere una arquitectura modular al estilo de los pipelines de difusión, donde un transformer de política opera sobre representaciones latentes derivadas de texto y vídeo.

No se dispone de datos sobre el número de parámetros del transformer, la composición del dataset de entrenamiento, el número de tokens o episodios vistos, ni sobre si se empleó RLHF, DPO u otro método de ajuste. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, mecanismos de memoria, etc.). La model card se limita a indicar el propósito: pesos de política para evaluación simulada en DexJoCo con perfiles de robot de brazo derecho y bimanual.

## Capacidades

- Generación de acciones de política robótica para evaluación simulada en el entorno DexJoCo.
- Perfiles de robot de brazo derecho y bimanual (según la model card).
- Componente de pipeline con codificador de texto congelado, lo que implica condicionamiento por instrucciones textuales, aunque no se detallan los idiomas ni el formato aceptado.
- Componente de VAE de vídeo congelado, lo que implica manejo de observaciones visuales o generación de vídeo dentro del pipeline.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de políticas robóticas en simulación: el snapshot está pensado explícitamente para evaluación en DexJoCo, de modo que se usaría como política de referencia para medir el desempeño de un brazo derecho o de un robot bimanual en tareas simuladas antes de transferir a hardware real.
- Investigación en manipulación bimanual: el perfil bimanual permite comparar estrategias de coordinación entre dos brazos en entornos simulados, usando el mismo pipeline y los mismos componentes congelados para aislar el efecto del transformer de política.
- Desarrollo de pipelines de robótica con `diffusers`/`hwm`: al incluir `model_index.json` con los componentes, se puede cargar el pipeline completo y sustituir o reentrenar componentes individuales (por ejemplo, el transformer) manteniendo fijos el text encoder y el VAE.
- Verificación de integridad de artefactos en entornos de producción: el repositorio incluye `SHA256SUMS`, por lo que se puede integrar una comprobación criptográfica en un pipeline de CI/CD antes de desplegar los pesos en un clúster de inferencia.
- Condicionamiento por lenguaje en tareas simuladas: gracias al text encoder congelado, se pueden lanzar instrucciones textuales para controlar la política en el simulador y estudiar la sensibilidad de la política a distintas formulaciones.
- Reproducibilidad de experimentos académicos: al ser un snapshot con componentes versionados (transformer, encoder, VAE, scheduler, processor), sirve como base reproducible para comparar futuras versiones de HWM o de otras políticas en el mismo benchmark DexJoCo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 27,4 GB en disco, por lo que la carga en precisión completa requiere al menos esa magnitud de memoria (repartida entre transformer, text encoder y VAE de vídeo); no se documenta el desglose por componente.
- GPU recomendadas: no disponible. Por el tamaño del snapshot, GPU de clase centro de datos (A100, H100) serían las candidatas razonables, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? no disponible; no se documentan cuantizaciones ni requisitos de memoria reducida.
- Opciones de despliegue: no disponible. La librería declarada es `hwm` con `pipeline_tag: robotics`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (ni parámetros, ni contexto, ni rendimiento, ni licencia de alternativas). Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0 DexJoCo | no disponible | no disponible | no disponible | no disponible | Hugging Face (24 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene contactar con HorizonRobotics antes de cualquier despliegue productivo.
- Idiomas no disponibles: no se especifica qué lenguas acepta el text encoder congelado ni si el condicionamiento textual funciona fuera del inglés.
- Ausencia total de benchmarks: no hay métricas que permitan estimar el rendimiento de la política en DexJoCo ni compararla con otras.
- Modelo orientado a simulación: la model card indica que los pesos son para evaluación simulada en DexJoCo; no hay evidencia de transferencia a robots reales.
- Repositorio muy reciente y con poca adopción (24 descargas, 0 likes): no hay retroalimentación de la comunidad que permita detectar problemas de integración.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero no se documenta el comportamiento de la política ante instrucciones fuera de distribución.
- Tamaño del snapshot (27,4 GB): requiere almacenamiento y ancho de banda considerables; se recomienda verificar la integridad con `sha256sum --check SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-DexJoCo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
