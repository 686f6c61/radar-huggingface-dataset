# m7hamed/waffar-source

## Resumen

Waffar (وفّر, "ahorrar" en arabe) es un repositorio publicado en Hugging Face por el usuario m7hamed que no contiene pesos de un modelo de lenguaje, sino el codigo fuente de una aplicacion agentica de gestion energetica domestica. El sistema lee facturas electricas y pantallas de contador a partir de imagenes, identifica el tramo tarifario en el que se encuentra el usuario, detecta los saltos de tramo (cliffs) de la tarifa egipcia y genera un plan de ahorro combinando acciones sobre electrodomesticos. El proyecto se presento en la pista Agentic AI & Autonomous Intelligent Systems del AI Summit 2026 de la Universidad Arabe Abierta.

La relevancia tecnica no reside en un modelo propio, sino en el patron de orquestacion: un agente LLM (gpt-oss-120b servido via Groq) que delega todos los calculos numericos en herramientas deterministas escritas en Python, con calibracion por optimizacion restringida (SLSQP) y busqueda combinatoria sobre la tarifa real. La lectura de imagenes se delega en un modelo de vision y la transcripcion de audio en whisper-large-v3-turbo.

No hay informacion disponible sobre arquitectura de red neuronal, numero de parametros, longitud de contexto ni licencia del contenido del repositorio. Esta ficha documenta, por tanto, la aplicacion y su diseno, no un modelo entrenado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una aplicacion FastAPI; el LLM es externo, gpt-oss-120b via Groq) |
| Parametros totales | no disponible (el repositorio no publica pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe egipcio coloquial (interfaz y respuestas); sin datos formales de cobertura |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; el codigo es Python) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. La arquitectura es una aplicacion FastAPI que expone una interfaz web y actua como orquestador de un agente LLM. El agente recibe entrada multimodal (imagen, audio o texto) y emite llamadas a herramientas que devuelven JSON: read_photo (modelo de vision), record_bill, calculate_bill, analyze_tier_jump, save_appliances, breakdown, make_savings_plan, add_meter_reading, forecast_month y set_alert. Todos los valores numericos provienen de modulos deterministas (app/tariff.py y app/appliances.py), no de la generacion del modelo.

La innovacion destacable es la separacion estricta entre razonamiento del LLM y calculo. La calibracion de estimaciones de consumo por electrodomestico se plantea como un problema de minimos cuadrados con restriccion de suma igual al consumo real de la factura, resuelto con SLSQP, donde los aparatos de estimacion incierta (aire acondicionado, calentador) tienen mayor flexibilidad que los de consumo estable. El plan de ahorro se obtiene por busqueda combinatoria sobre todas las combinaciones de acciones permitidas (como maximo una accion por grupo) evaluadas contra la tarifa real, de modo que bajar de tramo recibe el peso correcto. La prediccion mensual usa regresion lineal sobre lecturas del contador. No se documentan datos de entrenamiento, RLHF ni DPO porque no aplica.

## Capacidades

- Lectura de facturas electricas y pantallas de contador mediante modelo de vision (qwen3.8-27b segun la model card).
- Transcripcion de audio con whisper-large-v3-turbo.
- Identificacion del tramo tarifario y deteccion de saltos de tramo con impacto economico cuantificado.
- Calibracion de estimaciones de consumo por electrodomestico contra el total facturado.
- Generacion de planes de ahorro por busqueda combinatoria sobre la tarifa vigente.
- Prediccion de consumo mensual y alertas previas al cambio de tramo, con margen diario en kWh.
- Tool calling / function calling orquestado por el agente LLM.
- Razonamiento multi-paso: lectura, registro, analisis, planificacion y alerta en una sola sesion.
- Respuestas en arabe egipcio coloquial con tarjetas de resultado.

## Casos de uso

- Atencion al cliente de una distribuidora electrica: el agente lee la foto de la factura del usuario, identifica el tramo y explica en dialecto local por que ha subido el importe, con cifras calculadas por herramientas deterministas en lugar de estimaciones del modelo.
- Auditoria energetica domestica: el usuario fotografia la etiqueta de potencia de sus aparatos y el sistema calibra el reparto de consumo contra la factura real, senalando los aparatos con mayor contribucion.
- Planificacion de ahorro con restriccion tarifaria: la busqueda combinatoria evalua combinaciones de acciones y devuelve la de mayor ahorro sin degradar el confort, teniendo en cuenta el salto de tramo.
- Seguimiento de contador y alertas: con lecturas periodicas, la regresion lineal proyecta el consumo del mes y avisa antes de superar el umbral del tramo, indicando los kWh diarios disponibles.
- Integracion en un portal de autoservicio: el backend FastAPI puede desplegarse detras de un portal existente para ofrecer diagnostico tarifario automatizado con trazabilidad de cada cifra.
- Prototipo de agentes para dominios regulados: sirve como referencia de patron en el que el LLM nunca genera numeros regulatorios, sino que invoca funciones auditables, util para equipos que disenan asistentes en energia, seguros o fiscalidad.
- Demostracion docente de orquestacion multimodal: el repositorio incluye pruebas con pytest y un flujo completo imagen-audio-texto, aprovechable en formacion sobre agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no requiere GPU local: la inferencia LLM y de vision se delega en la API de Groq mediante clave WAFFAR_GROQ_API_KEY.
- CPU suficiente para ejecutar FastAPI, numpy y scipy; el entorno documentado usa Python 3.12 en Windows.
- VRAM estimada para inferencia local: no disponible (no se distribuyen pesos).
- GPU recomendadas: no aplica para el despliegue documentado; para autohospedar gpt-oss-120b o un modelo de vision de ~27B harian falta GPUs de clase A100/H100, dato no confirmado en la informacion.
- Despliegue: uvicorn con FastAPI en el puerto 8010; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la API externa y de los limites por minuto, que la model card mitiga rotando varias claves (WAFFAR_GROQ_API_KEYS).

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Waffar (m7hamed) | Aplicacion agentica sobre LLM externo | no disponible | no disponible | no disponible | Calculo determinista con SLSQP y busqueda combinatoria |
| Asistentes de gestion energetica comerciales | Producto cerrado | no disponible | no disponible | propietaria | Sin trazabilidad del calculo publica |
| Agentes LLM genericos con tool calling | Framework | segun modelo base | segun modelo base | segun framework | Requieren implementar las herramientas de dominio |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado; quien busque pesos o una model card de un LLM no los encontrara aqui.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial o de redistribucion.
- Las tarifas estan codificadas para el mercado egipcio (precios de 68 a 289 piastras por tramo segun el decreto del 31 de julio de 2026) y no son trasladables a Espana sin reescribir app/data/tariff_2026.json.
- La propia model card advierte que las tasas de servicio al cliente son estimadas y deben contrastarse con facturas reales.
- Dependencia de una API externa (Groq) y de sus limites de peticiones por minuto; la solucion de rotacion de claves es un parche operativo, no una garantia de servicio.
- Riesgo de alucinacion acotado por diseno en las cifras, pero no eliminado en la redaccion de explicaciones y recomendaciones.
- La lectura de imagenes depende de la calidad de la foto y de un modelo de vision de terceros; no se documentan tasas de error de OCR.
- Idioma limitado al arabe egipcio coloquial en la interfaz; sin datos de soporte multilingue.
- Proyecto de hackathon sin senales de mantenimiento ni versionado publico (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/m7hamed/waffar-source
- gpt-oss-120b en Groq (proveedor de inferencia citado): https://console.groq.com
- Documentacion de FastAPI: https://fastapi.tiangolo.com
- Documentacion de uvicorn: https://www.uvicorn.org
- Documentacion de SciPy (SLSQP): https://docs.scipy.org/doc/scipy/reference/optimize.minimize-slsqp.html
