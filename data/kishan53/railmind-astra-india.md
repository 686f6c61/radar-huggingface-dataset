# kishan53/railmind-astra-india

## Resumen

RailMind Astra India es un prototipo funcional publicado en Hugging Face por el usuario kishan53. No se trata de un modelo de lenguaje entrenado, sino de una aplicación Gradio que combina un clasificador de intenciones derivado de una taxonomía sintética, recuperación sobre una base de datos SQLite y reglas de seguridad para pasajeros con comportamiento fail-closed (ante la duda, responde que no sabe). El propio autor lo describe explícitamente como "not a fine-tuned LLM" y aclara que no es un servicio oficial de Indian Railways.

El alcance actual se limita a la estación de Bhubaneswar (BBS): identidad de la estación y referencias históricas de servicios a nivel de estación. No incluye posiciones de instalaciones por andén, grafo de rutas, ni conexión con APIs en vivo de trenes, PNR o andenes. La interfaz está diseñada para responder "desconocido" en lugar de inventar direcciones.

Su relevancia es limitada como pieza de investigación: sirve como ejemplo de diseño fail-closed para asistentes de dominio restringido, pero no aporta un modelo base reutilizable ni métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un LLM; aplicación Gradio con clasificador de intenciones por taxonomía sintética + recuperación SQLite + reglas de seguridad |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (no publica pesos; el repositorio es una app Gradio con `app.py`) |

## Arquitectura y entrenamiento

El sistema no emplea un transformer ni un modelo preentrenado. Según la model card, se compone de tres capas: un clasificador de intenciones derivado de una taxonomía sintética, una capa de recuperación sobre SQLite y un conjunto de reglas de seguridad para pasajeros que operan en modo fail-closed. El SDK declarado es Gradio 5.49.1 con `app_file: app.py`.

No se documenta ningún proceso de entrenamiento, dataset, número de tokens, ajuste por RLHF/DPO ni innovación técnica asociada. El paquete de estación incluido cubre la identidad de Bhubaneswar (BBS) y referencias históricas de servicios a nivel de estación; no hay grafo de rutas ni posiciones de instalaciones por andén. Tampoco se conectan APIs en vivo de trenes, PNR ni andenes.

## Capacidades

- Clasificación de intenciones dentro de una taxonomía sintética limitada al dominio ferroviario de la estación BBS.
- Recuperación de información histórica de servicios de la estación desde SQLite.
- Aplicación de reglas de seguridad para pasajeros con comportamiento fail-closed: cuando no hay dato, responde "desconocido".
- Interfaz web servida mediante Gradio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües documentadas.
- No dispone de modo de razonamiento, visión ni audio.
- No ofrece información en tiempo real (trenes, PNR, andenes).

## Casos de uso

- Consulta de identidad de estación: un usuario pregunta por Bhubaneswar (BBS) y el sistema devuelve la información identificativa almacenada en SQLite, sin inventar datos adicionales.
- Consulta de servicios históricos de la estación: el clasificador de intenciones enruta la pregunta a la capa de recuperación y devuelve las referencias históricas disponibles a nivel de estación.
- Demostración de diseño fail-closed: útil como referencia para equipos que quieran ver cómo estructurar un asistente de dominio restringido que responda "desconocido" en lugar de alucinar direcciones o andenes.
- Prototipo educativo de pipeline clasificador + recuperación: sirve para ilustrar una arquitectura mínima de intención más búsqueda sobre SQLite en un contexto Gradio.
- Pruebas de interfaz Gradio: el repositorio puede desplegarse como Space para validar el flujo de UI sin depender de un LLM.
- Base para ampliación a otras estaciones: el paquete actual de BBS puede tomarse como plantilla para añadir nuevas estaciones y referencias históricas, siempre que se mantenga el comportamiento fail-closed.
- Evaluación de riesgos de dominio: permite estudiar cómo se comporta un asistente sin APIs en vivo cuando el usuario pregunta por andenes o rutas, verificando que la respuesta sea "desconocido".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo; el repositorio es una aplicación Gradio con SQLite, sin pesos de red neuronal publicados.
- GPU recomendadas: no disponibles; el despliegue no requiere GPU según la información proporcionada.
- Cabe en consumer GPU: no aplica (no hay modelo que cargar en GPU).
- Opciones de despliegue: Gradio 5.49.1 como SDK declarado, con `app.py` como punto de entrada; ejecutable como Hugging Face Space o localmente con el entorno Gradio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El autor indica explícitamente que no es un LLM ajustado, por lo que no hay modelos comparables de la misma categoría en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RailMind Astra India | No aplica (app Gradio + SQLite) | No disponible | Sin benchmarks publicados | No disponible | Repositorio Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un LLM ajustado: el autor lo declara explícitamente; no debe presentarse como modelo de lenguaje.
- No es un servicio oficial de Indian Railways; cualquier uso debe evitar implicar afiliación oficial.
- Cobertura geográfica mínima: solo Bhubaneswar (BBS) con referencias históricas a nivel de estación.
- Sin posiciones de instalaciones por andén ni grafo de rutas: no puede responder preguntas de orientación dentro de la estación.
- Sin APIs en vivo: no hay datos actuales de trenes, PNR ni andenes.
- Comportamiento fail-closed: responde "desconocido" cuando falta información, lo que limita la utilidad práctica pero reduce el riesgo de alucinación.
- Licencia no disponible: no se puede asumir uso comercial sin confirmación del autor.
- Idiomas no documentados: no se garantiza soporte multilingüe.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- Clasificador de intenciones derivado de taxonomía sintética: la cobertura de intenciones fuera de la taxonomía definida será limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kishan53/railmind-astra-india
