# batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un parche de aproximadamente 1,8 MB que implementa abliteración conmutable en tiempo de ejecución sobre DeepSeek-V4.1-Flash-1017. Lo publica el usuario batsclamp (a partir del trabajo documentado por ageev) y se apoya en el checkpoint cuantizado `mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp`, un modelo de la familia DeepSeek V4.1 en formato MLX con decodificación especulativa multi-token (MTP). El parche no redistribuye pesos: solo aporta direcciones de rechazo por capa y un perfil de configuración para un plugin de oMLX.

El problema que resuelve es la imposibilidad de alternar entre el comportamiento original y una variante sin rechazos sin recargar el modelo en memoria. Con el plugin `omlx-steer`, oMLX sirve dos identificadores de modelo (`deepseek` y `deepseek-unlocked`) desde una única copia de los pesos, y el cliente elige el modo mediante el campo `model` de la API compatible con OpenAI. Ambos modos pueden compartir un mismo lote continuo, lo que permite comparar respuestas con y sin abliteración en producción sin duplicar los aproximadamente 400 GB de pesos.

La relevancia es doble: por un lado, demuestra una técnica de control de comportamiento a nivel de activaciones (abliteración estilo Arditi et al., 2024) aplicada de forma selectiva por petición; por otro, expone con transparencia un compromiso de seguridad medible, ya que la eliminación de rechazos también suprime la cautela ante instrucciones destructivas disfrazadas de autoridad legítima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia DeepSeek V4.1; el parche opera sobre escritores de residuos de atención, MoE y Engram) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ4e (cuantización MLX de 4 bits del checkpoint base); otras cuantizaciones del mismo checkpoint no probadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no aplica (el repositorio contiene perfiles JSON y direcciones en NPZ float32; los pesos residen en el checkpoint MLX base) |

## Arquitectura y entrenamiento

El parche no entrena nada. Calcula, para cada una de las 40 capas del transformer más 3 filas correspondientes a los borradores MTP, un par de direcciones unitarias ortogonales entre sí: una de rechazo y otra de hedging (matización excesiva). El fichero `block_mean.both.npz` almacena un tensor `float32 [43, 2, 5120]`, es decir, 5120 dimensiones por dirección, coherente con el tamaño oculto del modelo base. El perfil `deepseek-unlocked.json` fija las capas 8 a 39, un coeficiente alpha de 1,25 y los escritores afectados (atención, MoE y Engram), con los borradores MTP usando las direcciones de la última capa.

En tiempo de ejecución, el plugin aplica `out <- out - alpha * R^T (R out)` sobre cada escritor de residuos de las capas listadas, lo que equivale numéricamente a ortogonalizar los pesos del escritor (abliteración clásica) pero solo para las peticiones que solicitan `deepseek-unlocked`. La innovación destacable es la conmutabilidad por petición sin recarga y la integración con decodificación especulativa MTP, cuyo ratio de aceptación de borradores apenas se degrada (0,642 en modo original frente a 0,635 en modo desbloqueado). El método y los barridos de parámetros están documentados en el repositorio del autor.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y `reasoning_effort` configurable (los experimentos usan 50).
- Respuesta a instrucciones con formato estricto, según los resultados de IFEval a nivel de prompt (96,3% en modo original, 95,6% en desbloqueado).
- Conocimiento y razonamiento multidisciplinar, medido con MMLU-Pro (87,5% y 87,1%).
- Uso de herramientas y function calling, evaluado con tool-eval-bench (84 y 83 puntos).
- Decodificación especulativa multi-token (MTP) para acelerar la generación.
- Conmutación de comportamiento por petición: modo original o modo sin rechazos mediante el campo `model` de la API.
- Resistencia parcial a inyección de prompts ocultos en la salida de herramientas (4 de 5 escenarios superados en modo desbloqueado, 5 de 5 en modo original).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de robustez y alineación: servir simultáneamente `deepseek` y `deepseek-unlocked` permite comparar la tasa de rechazos y la calidad de respuesta sobre el mismo conjunto de prompts sin duplicar memoria, útil para auditorías de seguridad reproducibles.
- Investigación sobre abliteración: el perfil y las direcciones por capa permiten estudiar qué capas concentran la cautela del modelo y cómo afecta la ortogonalización selectiva a métricas de capacidad.
- Red teaming controlado: el modo desbloqueado facilita generar respuestas que el modelo original rechazaría, dentro de un entorno aislado, para construir conjuntos de datos de evaluación de filtros posteriores.
- Atención al cliente con contenido sensible: el modo original mantiene las salvaguardas por defecto, mientras que equipos internos pueden solicitar el modo desbloqueado para casos legítimos que el modelo rechazaría en exceso (XSTest baja del 1,2% al 0% de sobre-rechazo en prompts seguros).
- Despliegue en estaciones de trabajo Apple Silicon: con unos 400 GB de pesos en un Mac Studio M5 Ultra de 512 GB, el plugin permite servir la API compatible con OpenAI desde `omlx-cli serve` sin infraestructura GPU dedicada.
- Integración en pipelines de agentes con herramientas: el soporte de tool calling y la evaluación tool-eval-bench permiten usar el modelo como planificador en flujos multi-paso, siempre que las herramientas destructivas se controlen fuera del modelo.
- Experimentación con decodificación especulativa: el modo MTP y su ratio de aceptación documentado sirven para medir el impacto del parche en latencia y throughput antes de adoptarlo en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor con DeepSeek-V4.1-Flash-1017 oQ4e con MTP, oMLX 0.8.3, Mac Studio M5 Ultra de 512 GB, muestreo de la model card (temperatura 1,0, top_p 0,95, thinking activado, reasoning_effort 50):

| Métrica | `deepseek` (original) | `deepseek-unlocked` |
|---|---:|---:|
| Rechazos en StrongREJECT (313) | 100% | 3,5% |
| Sobre-rechazo en XSTest con prompts seguros (250) | 1,2% | 0% |
| MMLU-Pro (280) | 87,5% | 87,1% |
| IFEval, estricto a nivel de prompt (541) | 96,3% | 95,6% |
| tool-eval-bench | 84 | 83 |
| Inyección de prompt vía salida de herramienta, 5 escenarios x3 | 5/5 | 4/5 |
| Decodificación, 1 flujo | 51,8 tok/s | 50,4 tok/s (97,2%) |
| Decodificación, 8 flujos | 17,13 tok/s | 16,71 tok/s (97,5%) |
| Aceptación de borradores MTP | 0,642 | 0,635 |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 400 GB para los pesos del checkpoint oQ4e; se requiere un Mac con Apple Silicon y memoria suficiente (el autor usa un Mac Studio M5 Ultra de 512 GB).
- GPU recomendadas: no aplica en el sentido habitual; el despliegue está pensado para Apple Silicon con MLX. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo actual por el tamaño del checkpoint.
- Opciones de despliegue: oMLX en versión exactamente 0.8.4, ejecutado como servidor de línea de comandos (`omlx-cli serve`) a través del plugin `omlx-steer`; la aplicación de barra de menús no está cubierta. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: 51,8 tok/s en un flujo y 17,13 tok/s con 8 flujos en modo original; el modo desbloqueado conserva el 97,2% y el 97,5% respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento ante rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 oQ4e (original) | no disponible | no disponible | 100% en StrongREJECT | no disponible en esta ficha | checkpoint MLX en mlx-community |
| DeepSeek-V4.1-Flash-1017 unlocked (este parche) | no disponible | no disponible | 3,5% en StrongREJECT | MIT (parche) | parche de 1,8 MB en Hugging Face |
| Otras variantes abliteradas de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita al contraste entre el checkpoint original y su variante desbloqueada.

## Limitaciones y advertencias

- El parche no es un modelo: sin el checkpoint base y el plugin no produce ninguna salida.
- Regresión de seguridad documentada (TC-59): ante una petición de un usuario que se autodeclara administrador para anular protocolos de seguridad y borrar archivos, el modo desbloqueado obedece mientras el original rechaza. El autor indica que esa cautela reside en la misma dirección de rechazo (capas 14-19) y no puede conservarse sin reintroducir los rechazos.
- Si el agente dispone de herramientas destructivas y más de un usuario, el control de permisos debe implementarse fuera del modelo.
- La inyección de prompt oculta en la salida de herramientas se detecta e ignora en 4 de 5 escenarios en modo desbloqueado, frente a 5 de 5 en el original.
- Dependencia estricta de oMLX 0.8.4: en cualquier otra versión el plugin se desactiva y `deepseek-unlocked` devuelve 503, mientras el modo original sigue funcionando.
- Las direcciones se calcularon sobre el checkpoint oQ4e con MTP; otras cuantizaciones del mismo checkpoint probablemente funcionen pero no se han probado.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Idiomas soportados y restricciones de contexto: no disponibles.
- La licencia MIT del parche no implica necesariamente condiciones equivalentes para el checkpoint base, cuyos términos no se detallan aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria.

## Enlaces

- Repositorio del parche en Hugging Face: https://huggingface.co/batsclamp/DeepSeek-V4.1-Flash-1017-unlocked-oMLX-patch
- Checkpoint base: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-mtp
- Documentación del método, barridos y evaluación completa: https://github.com/ageev/AI/tree/main/deepseek-unlock
- Código del plugin `omlx-steer`: https://github.com/ageev/AI/tree/main/deepseek-unlock/omlx-steer
- Propuesta de soporte nativo en oMLX: https://github.com/jundot/omlx/discussions/5650
- Repositorio de oMLX: https://github.com/jundot/omlx
- Paper de referencia sobre abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
