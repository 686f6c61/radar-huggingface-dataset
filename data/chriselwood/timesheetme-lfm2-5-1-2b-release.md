# ChrisElwood/timesheetme-lfm2.5-1.2b-release

## Resumen

TimesheetMe LFM2.5-1.2B es un ajuste fino del modelo LiquidAI/LFM2.5-1.2B-Instruct desarrollado por ChrisElwood (TimesheetMe) para su aplicación de escritorio de Mac y Windows que genera partes de horas (timesheets) mediante IA local. El modelo resuelve una tarea muy concreta: a partir del texto OCR de una captura de pantalla y de la lista de proyectos del usuario, devuelve en una sola llamada una entrada de timesheet de una frase y el proyecto correspondiente (o null).

Se trata de un modelo de 1.170.340.608 parámetros (aproximadamente 1,2 mil millones) distribuido en formato GGUF Q4_K_M para llama.cpp, con un tamaño de repositorio de 3,7 GB. El prompt está integrado en la aplicación y la salida se estructura como JSON con tres claves: summary, project_number y confidence. El entrenamiento se realizó sobre capturas sintéticas y capturas reales pseudonimizadas.

La relevancia de este modelo es doble. Por un lado, ilustra el patrón de modelos pequeños especializados que se ejecutan localmente en el escritorio del usuario sin enviar datos a la nube. Por otro, su licencia (TimesheetMe Model License v1.0) es extremadamente restrictiva: solo permite ejecutar el modelo dentro de la aplicación TimesheetMe, prohibiendo explícitamente su uso fuera de ella, la redistribución, el ajuste fino y cualquier uso comercial distinto del uso de la propia aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM2.5-1.2B-Instruct de Liquid AI) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles y frances (los resumenes siguen el idioma de la pantalla) |
| Licencia | TimesheetMe Model License v1.0 (sujeta tambien a LFM Open License v1.0) |
| Formato de pesos | GGUF (Q4_K_M) para llama.cpp; repo de 3,7 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct de Liquid AI. No se detalla en la informacion disponible la arquitectura interna del modelo base (transformer, híbrido u otra), por lo que este dato queda como no disponible. El ajuste se realizó sobre el dataset timesheet_sft_v10, compuesto por capturas de pantalla sintéticas (personas y proyectos generados, incluidos proyectos de vida personal) y capturas reales pseudonimizadas en las que se sustituyeron personas, proyectos, clientes, instituciones, direcciones y correos electrónicos.

El entrenamiento cubre varias llamadas de la aplicación, no solo la generación de la entrada de timesheet: síntesis de sesión, fusión de entradas, reescritura de alto nivel, palabras clave de proyecto y comprobación de nombres de persona, con los mismos prompts que usa la aplicación. La salida esperada es un JSON con las claves summary (cadena), project_number (número o null) y confidence (número). La model card recomienda usar temperatura 0 y un esquema JSON (grammar) para las tres claves, tal como hace la aplicación. No se especifica en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de resúmenes de una frase a partir del texto OCR de una captura de pantalla.
- Clasificación y emparejamiento con el proyecto correspondiente de la lista del usuario, con posibilidad de devolver null (sin proyecto).
- Salida estructurada en JSON con tres claves (summary, project_number, confidence).
- Síntesis de sesión y fusión de entradas de timesheet.
- Reescritura de alto nivel de entradas existentes.
- Extracción de palabras clave de proyecto.
- Comprobación de nombres de persona.
- Multilingüe limitado: inglés y francés (los resúmenes siguen el idioma de la pantalla).
- No se documenta soporte de tool calling, function calling, agentes, visión nativa ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación automática de partes de horas en la aplicación TimesheetMe: a partir de una captura de pantalla, el modelo produce una entrada de una frase y la asigna al proyecto correcto, eliminando la necesidad de cronómetros manuales.
- Clasificación de actividad por proyecto: dado el OCR de la pantalla y la lista de proyectos del usuario, el modelo decide a qué proyecto pertenece la actividad o si no corresponde a ninguno (null), con un nivel de confianza asociado.
- Fusión de entradas duplicadas: cuando la aplicación detecta varias capturas de la misma sesión de trabajo, el modelo sintetiza y fusiona las entradas en una sola descripción coherente.
- Reescritura de descripciones: el modelo reformula entradas de timesheet existentes para mejorar su redacción o adecuarlas al nivel de detalle requerido por el cliente.
- Extracción de palabras clave de proyecto: a partir del texto de las capturas, el modelo identifica términos relevantes que ayudan a etiquetar y organizar los proyectos del usuario.
- Comprobación de nombres de persona: el modelo verifica la presencia o coherencia de nombres de persona en el texto OCR, útil para la pseudonimización y el control de privacidad.
- Procesamiento local con privacidad: al ejecutarse en el escritorio del usuario dentro de la aplicación, las capturas de pantalla nunca salen del ordenador, lo que lo hace adecuado para entornos con requisitos estrictos de confidencialidad.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los de validación sobre personas sintéticas retenidas (held-out synthetic personas):

| Metrica | Resultado |
|---|---|
| Precision de proyecto (incluye "sin proyecto") | 93,6% |
| Precision de proyecto con descripciones degradadas | 89,9% |
| Precision de proyecto en personas de vida personal | 84,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización Q4_K_M y 1,17 mil millones de parámetros, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño y la cuantización Q4_K_M, aunque el fabricante no lo especifica.
- Opciones de despliegue: llama.cpp (formato GGUF Q4_K_M). La licencia prohíbe explícitamente su uso fuera de la aplicación TimesheetMe, incluidos llama.cpp, Ollama, LM Studio, Jan, Docker o cualquier API alojada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables de otros modelos en la información proporcionada, y la licencia restrictiva impide el uso fuera de la aplicación, lo que limita la comparación práctica. Se indica a continuación lo que se conoce del modelo base y de la categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TimesheetMe LFM2.5-1.2B | 1,17 B | No disponible | TimesheetMe Model License v1.0 (solo uso dentro de la app) | GGUF en Hugging Face, uso restringido |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2 B (aprox.) | No disponible | LFM Open License v1.0 | Disponible en Hugging Face |
| Otros modelos pequenos de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia extremadamente restrictiva: solo se permite descargar el modelo y ejecutarlo dentro de la aplicación TimesheetMe. Queda prohibido ejecutarlo fuera de la app (incluidos llama.cpp, Ollama, LM Studio, Jan, Docker o APIs alojadas), redistribuirlo, replicarlo, re-cuantizarlo, ajustarlo, fusionarlo, destilarlo o usar sus salidas para entrenar otro modelo.
- Uso comercial limitado: cualquier uso comercial distinto del uso de la propia aplicación requiere permiso escrito de TimesheetMe (support@timesheetme.com).
- Sujeto también a la LFM Open License v1.0, incluido su umbral de uso comercial; cuando ambas licencias difieren, prevalece la más restrictiva.
- El incumplimiento de la licencia la extingue automáticamente y obliga a eliminar todas las copias (sección 6).
- Riesgo de error en la salida: el modelo se proporciona "tal cual", sin garantía, y sus resultados pueden ser incorrectos; se recomienda revisar los timesheets y las facturas antes de enviarlos (secciones 7 y 8 de la licencia).
- Idiomas limitados a inglés y francés; no se documenta soporte de otros idiomas.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas en la información disponible.
- La precisión de proyecto cae al 84,0% en personas de vida personal y al 89,9% con descripciones de proyecto degradadas, lo que indica degradación en escenarios menos estructurados.
- Los botones "Use this model" y fragmentos de código de la página de Hugging Face son generados automáticamente y no otorgan derecho alguno a ejecutar el modelo fuera de la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChrisElwood/timesheetme-lfm2.5-1.2b-release
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Aplicación TimesheetMe: https://timesheetme.com/
- Cómo funciona la IA local: https://timesheetme.com/local-ai-timesheet/
- Contacto para licencias: support@timesheetme.com
