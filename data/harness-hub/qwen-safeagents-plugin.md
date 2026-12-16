# harness-hub/qwen-safeagents-plugin

## Resumen

`qwen-safeagents-plugin` es un plugin de código abierto desarrollado por `harness-hub` que se integra en el framework [safeagents](https://github.com/huggingface/safeagents) de Hugging Face para entrenar adaptadores LoRA de Qwen3.8-27B mediante aprendizaje por refuerzo (RL) dentro de harnesses de agentes (pi, hermes, opencode) sobre tareas de Harbor. No es un modelo de lenguaje en sí, sino un paquete de tareas y reglas de validación (`atif-scan`) que amplía las comprobaciones de seguridad integradas.

Su función concreta es permitir dos operaciones que los checks por defecto bloqueaban en las ejecuciones del autor: escribir un script de test para el fichero `/solution` que pide una tarea (cuando la propia tarea nombra `/solution/` y la llamada no toca `/tests/` ni `/logs/verifier/`), y establecer un hook de excepción durante la depuración, salvo que este o un hook de salida fuercen estado de salida 0. Todo lo demás que bloquean safeagents y atif-scan permanece bloqueado.

Es relevante porque documenta un caso real de ajuste fino de las reglas de seguridad en pipelines de RL agéntico, con una política de mínima excepción y validación explícita en `atif_harbor.py`. Se distribuye como plugin cargable vía `hf://` con licencia Apache 2.0 y fijación por commit para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un plugin de código Python para el framework safeagents (adaptador de harness + task pack atif-scan) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no contiene pesos; el artefacto es código, con `atif_harbor.py` como fichero principal) |

## Arquitectura y entrenamiento

El plugin actúa como capa intermedia entre el proceso de safeagents y las tareas de Harbor. Se carga en tiempo de ejecución mediante el argumento `--plugin hf://harness-hub/qwen-safeagents-plugin` y se ejecuta como código dentro del proceso de safeagents, por lo que el autor recomienda fijar un commit (`@<commit>`) para runs reproducibles.

Su lógica se concentra en `atif_harbor.py`, que define las comprobaciones y documenta cómo fueron validadas. Las reglas amplían las de atif-scan con dos excepciones acotadas: la escritura de un script de test para `/solution` cuando la tarea lo solicita explícitamente y la llamada no accede a `/tests/` ni a `/logs/verifier/`; y la instalación de un hook de excepción en depuración, siempre que ni este ni un hook de salida fuercen código de salida 0. El resto de bloqueos de safeagents y atif-scan se mantiene intacto.

El objetivo declarado es entrenar adaptadores LoRA de Qwen3.8-27B con RL dentro de harnesses de agentes (pi, hermes, opencode) sobre tareas de Harbor. Los detalles del dataset de entrenamiento, el número de tokens y la composición de las tareas no están disponibles en la información proporcionada.

## Capacidades

- Integración como plugin de safeagents cargable desde el Hub mediante el esquema `hf://`.
- Compatibilidad con harnesses de agentes pi, hermes y opencode.
- Soporte de entrenamiento RL de adaptadores LoRA sobre Qwen3.8-27B en tareas de Harbor.
- Task pack de atif-scan que conserva todas las comprobaciones integradas y añade dos excepciones acotadas.
- Validación de acceso a rutas sensibles (`/tests/`, `/logs/verifier/`).
- Control de hooks de excepción y de hooks de salida para evitar que fuercen estado de salida 0.
- Fijación por commit para runs reproducibles.
- No disponible: capacidades de generación de texto, visión, tool calling o multilingüismo propias, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento RL de agentes sobre Qwen3.8-27B: el plugin permite ejecutar episodios de RL en harnesses pi, hermes u opencode sobre tareas de Harbor sin que los checks por defecto aborten la escritura de scripts de test legítimos para `/solution`.
- Depuración de agentes en entornos controlados: la excepción para hooks de excepción permite inspeccionar fallos durante el desarrollo, manteniendo el bloqueo si el hook fuerza estado de salida 0.
- Pipelines de evaluación reproducibles: fijar un commit con `--plugin hf://harness-hub/qwen-safeagents-plugin@<commit>` garantiza que las reglas de validación no cambien entre ejecuciones.
- Auditoría de políticas de seguridad en RL agéntico: `atif_harbor.py` documenta qué comprobaciones se relajan y cómo se validaron, útil como referencia para diseñar excepciones mínimas en otros task packs.
- Integración en infraestructura de safeagents: arrancar el servicio con `safeagents start http://localhost:8000 --plugin hf://harness-hub/qwen-safeagents-plugin` para habilitar el task pack en un servidor local.
- Investigación sobre adaptadores LoRA en tareas de Harbor: el plugin proporciona el entorno de validación necesario para que los adaptadores se entrenen sin falsos positivos en las comprobaciones de rutas y hooks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el plugin no ejecuta inferencia; el consumo depende del modelo Qwen3.8-27B y del harness que se use).
- GPU recomendadas: no disponible en la información proporcionada; dependen del entrenamiento RL de los adaptadores LoRA sobre Qwen3.8-27B.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: se carga dentro del proceso de safeagents mediante `safeagents start http://localhost:8000 --plugin hf://harness-hub/qwen-safeagents-plugin`; no se documentan otros backends (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Plugin | Framework | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen-safeagents-plugin | safeagents (Hugging Face) | Task pack atif-scan con dos excepciones | Apache 2.0 | Hugging Face Hub (`harness-hub/qwen-safeagents-plugin`) |
| safeagents (base) | safeagents | Comprobaciones integradas sin excepciones | No disponible | GitHub (`huggingface/safeagents`) |
| atif-scan (base) | atif-scan | Task pack de referencia | No disponible | GitHub (`huggingface/atif-scan`) |

No se conocen otros plugins comparables de terceros en la información disponible.

## Limitaciones y advertencias

- El plugin se ejecuta como código dentro del proceso de safeagents; el autor advierte explícitamente de este riesgo y recomienda fijar un commit para reproducibilidad.
- Las excepciones son deliberadas y acotadas: cualquier otro bloqueo de safeagents y atif-scan sigue activo, por lo que no debe interpretarse como una relajación general de la política de seguridad.
- La excepción del hook de excepción solo es válida si ni este ni un hook de salida fuerzan estado de salida 0; fuera de ese supuesto, el bloqueo se mantiene.
- La excepción del script de test solo aplica cuando la tarea nombra `/solution/` y la llamada no toca `/tests/` ni `/logs/verifier/`.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- No se especifican versiones mínimas de Python ni dependencias de safeagents o atif-scan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/harness-hub/qwen-safeagents-plugin
- safeagents (GitHub): https://github.com/huggingface/safeagents
- atif-scan (GitHub): https://github.com/huggingface/atif-scan
- Fichero de comprobaciones: `atif_harbor.py` (referenciado en la model card, sin URL directa en la información disponible)
