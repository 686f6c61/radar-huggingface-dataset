# ChangYingdi/paygate-bilingual

## Resumen

PayGate-Bilingual es un clasificador de texto bilingüe (inglés y chino) desarrollado por ChangYingdi que evalúa solicitudes de pago emitidas por agentes de IA y las etiqueta en tres categorías: `allow` (permitir), `review` (revisión humana) o `block` (bloquear). El modelo está pensado como una capa de seguridad previa a la ejecución de pagos en sistemas agénticos, de modo que una transacción potencialmente fraudulenta o fuera de política se detenga antes de que se mueva dinero. Fue creado para el reto Adaption × HackCulture Adaptive Intelligence Challenge.

Técnicamente es un clasificador Naive Bayes multinomial sobre n-gramas de palabras y caracteres, entrenado con 1.230 ejemplos sintéticos bilingües generados de forma determinista (semilla 401) a partir de escenarios de política. No es un modelo generativo ni un LLM: es un clasificador ligero que se ejecuta con la biblioteca estándar de Python, sin GPU, en menos de un segundo.

Su relevancia radica en el nicho concreto que cubre: la seguridad de pagos en flujos agénticos, un área donde los LLM generalistas no ofrecen garantías deterministas ni latencias mínimas. La licencia MIT y la reproducibilidad completa del pipeline lo hacen fácil de auditar e integrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial con n-gramas de palabras y caracteres |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto, no generativo) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | no disponible (pipeline Python, sin pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial que combina n-gramas de palabras y de caracteres como características de entrada. La salida es una de tres etiquetas discretas: `allow`, `review` o `block`. No emplea redes neuronales profundas ni mecanismos de atención; su naturaleza estadística lo hace extremadamente ligero y determinista.

El entrenamiento se realizó sobre 1.230 ejemplos sintéticos bilingües (960 de entrenamiento y 270 de test) generados de forma determinista con semilla 401 a partir de escenarios de política: compras preaprobadas (`allow`), proveedores nuevos, subidas de precio, solicitudes urgentes con aspecto legítimo y división de límites (`review`), y monederos desconocidos, tarjetas de terceros, evasión de política y extracción de tarjetas regalo (`block`). El conjunto de test utiliza una familia de plantillas reservada que nunca aparece en entrenamiento, lo que aporta una medida más honesta de generalización. No se menciona RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Clasificación de solicitudes de pago en tres clases: `allow`, `review` y `block`.
- Procesamiento bilingüe inglés-chino en la misma tubería.
- Detección de patrones de riesgo definidos por política: proveedores desconocidos, subidas de precio, solicitudes urgentes sospechosas, división de límites, evasión de política y extracción de tarjetas regalo.
- Ejecución determinista y reproducible (semilla fija en la generación de datos).
- Inferencia en CPU con la biblioteca estándar de Python, sin dependencias de GPU ni frameworks de deep learning.
- No soporta tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un clasificador puntual.

## Casos de uso

- Pasarela de aprobación previa en agentes de compra: antes de que un agente ejecute un pago, se envía la solicitud al clasificador; si la etiqueta es `block`, se aborta la operación y se registra el intento. La latencia subsegundo lo hace viable en línea.
- Filtro de revisión humana en operaciones de alto importe: las solicitudes etiquetadas como `review` se enrutan a un panel de confirmación manual, reduciendo falsos positivos sin bloquear automáticamente transacciones legítimas.
- Detección de división de límites (limit-splitting): el clasificador reconoce solicitudes fragmentadas que, sumadas, superan el umbral autorizado, un patrón difícil de capturar con reglas simples de importe.
- Protección frente a extracción de tarjetas regalo y evasión de política: en plataformas de comercio electrónico con agentes que compran en nombre del usuario, el modelo actúa como segunda barrera ante intentos de convertir saldo en activos extraíbles.
- Auditoría y trazabilidad de decisiones: al ser un clasificador interpretable y determinista, cada decisión puede reproducirse y auditarse, lo que facilita el cumplimiento en entornos financieros regulados.
- Integración en pipelines de CI/CD para pruebas de seguridad de agentes: el pipeline de generación y entrenamiento se ejecuta en menos de un segundo, por lo que puede incluirse en tests automáticos que verifiquen que nuevas políticas de pago no degradan la clasificación.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (n=270):

| Sistema | Accuracy |
|---|---|
| Línea base de reglas por palabras clave | 0.322 |
| Este modelo (Naive Bayes multinomial, n-gramas de palabra y carácter) | 0.959 |

F1 por etiqueta: `allow` 0.94, `review` 0.93, `block` 1.00. Las métricas completas están en `metrics.json` del repositorio.

## Requisitos de hardware

- VRAM: 0 GB; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: ninguna; no requiere aceleración gráfica.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos contenedorizados sin GPU.
- Opciones de despliegue: ejecución directa con Python 3 y la biblioteca estándar; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador Naive Bayes).
- Latencia y throughput: el pipeline completo de entrenamiento se ejecuta en menos de un segundo; la inferencia individual es del orden de milisegundos, aunque no se publican cifras exactas de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| PayGate-Bilingual | Clasificador Naive Bayes (3 clases) | en, zh | MIT | Específico para políticas de pago en agentes; 0.959 de accuracy en test sintético |
| Clasificadores de texto de Hugging Face (p. ej. variantes de DistilBERT fine-tuned) | Transformer encoder | multilingüe | variable | Mayor coste computacional y dependencia de GPU para entrenamiento; no específicos de pagos |
| Reglas por palabras clave | Heurística | en, zh | no aplica | Línea base del propio autor con 0.322 de accuracy |

No se dispone de comparativas publicadas frente a otros clasificadores específicos de seguridad de pagos en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y generados por plantillas; las solicitudes reales de pago son más ruidosas y variadas, por lo que el rendimiento en producción puede degradarse respecto al 0.959 reportado.
- La etiqueta `review` debe tratarse siempre como "confirmación humana", nunca como aprobación automática.
- No sustituye a límites de gasto duros ni a controles de cumplimiento normativo; es una capa adicional.
- Solo cubre inglés y chino; otras lenguas no están soportadas.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre plantillas sintéticas puede sobrerrepresentar los patrones incluidos en la generación y fallar ante formulaciones atípicas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en solicitudes ambiguas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ChangYingdi/paygate-bilingual
- Repositorio de código y scripts de reproducción: incluidos en el propio repositorio de Hugging Face (`src/generate_dataset.py`, `src/train.py`, `metrics.json`); no se proporcionan URLs externas adicionales en la información disponible.
- Reto para el que fue creado: Adaption × HackCulture Adaptive Intelligence Challenge (sin URL proporcionada).
