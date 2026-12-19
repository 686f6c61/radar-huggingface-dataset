# aioas/orderpatch-4b

## Resumen

OrderPatch-4B es un adaptador LoRA publicado por aioas sobre el modelo base Qwen/Qwen3.5-4B, orientado a la comprensión de pedidos comerciales en entornos de tienda minorista de la India. Convierte un mensaje de cliente (por ejemplo, en WhatsApp) y el catálogo del comercio en una propuesta de edición de pedido estructurada, que puede ser aprobada, aclarada o descartada antes de escribirla en el sistema. El adaptador se distribuye como repositorio PEFT de 0,2 GB con pesos en safetensors y licencia Apache 2.0.

Su propuesta técnica es un flujo de tres acciones (`apply`, `clarify`, `reject`) con validación determinista posterior: el modelo propone, el código verifica productos, cantidades y unidades contra el catálogo y el mensaje, y una persona aprueba la escritura final. Cubre seis idiomas (inglés, hindi, kannada, tamil, telugu y marathi, además de mezclas) y se evalúa en 1.500 casos de OrderBench-IN y 300 casos sellados, con resultados de 87,5 % y 76,7 % de acierto frente a 3,1 % y 9,3 % del base sin entrenar.

Es relevante porque ataca un problema de producción poco cubierto: la normalización de pedidos en lenguaje natural mixto con catálogos reales, unidades de empaque variables (peti, cartón, bori) y necesidad de trazabilidad humana. El modelo no fija precios, no cobra ni cursa pedidos; su función es generar borradores revisables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parámetros totales | No disponible (base de 4B; tamaño del repo 0,2 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el README menciona uso con base en 4 bits en una simulación) |
| Idiomas soportados | en, hi, kn, ta, te, mr (más mezclas tipo Hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B mediante la librería PEFT. La versión publicada corresponde a una fusión interna denominada "merge 7+10", resultado de combinar con pesos iguales dos ejecuciones de AutoScientist (runs 7 y 10). El adaptador se acompaña de un prompt de sistema (`op-prompt-2`) y de un validador denominado Guard v3.5 que comprueba productos, cantidades y acciones contra el mensaje original, pudiendo vetar una edición y forzar una pregunta aclaratoria.

El entrenamiento se orienta a tres decisiones discretas (`apply`, `clarify`, `reject`) y a la construcción de líneas de pedido con unidades normalizadas según el tamaño de empaque del producto seleccionado. Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición, uso de RLHF o DPO: no disponible). El README indica que los catálogos de OrderBench no aparecen en los prompts de entrenamiento, verificado para las versiones v6 y v9. Los criterios de aceptación se fijaron antes de abrir el conjunto sellado: al menos 225 aciertos, como máximo 5 ediciones erróneas y al menos 45 aciertos más que el base; el modelo obtuvo 201 más.

## Capacidades

- Generación de texto estructurado para edición de pedidos: produce decisiones `apply`, `clarify` o `reject` y líneas de pedido con SKU, cantidad y unidad.
- Comprensión de mensajes comerciales en seis idiomas y en mezclas de idiomas (Hinglish, por ejemplo).
- Normalización de unidades de empaque: convierte "2 peti", "1 cartón" o "1 bori" a piezas o kilogramos según el tamaño de empaque del producto en el catálogo.
- Manejo de correcciones sobre un borrador existente (por ejemplo, cambiar una cantidad de 6 a 24 piezas).
- Petición de aclaración cuando un producto no existe en el catálogo o hay ambigüedad entre variantes (por ejemplo, Pivaro Tea 250g frente a 500g).
- Rechazo de mensajes que no son pedidos.
- Integración con validación determinista externa (Guard v3.5) y con un CLI de revisión que muestra totales en unidades base, diferencias y preguntas al comprador.
- Modo imagen experimental, según el README.
- No fija precios, no procesa pagos ni cursa pedidos.

## Casos de uso

- Atención al cliente en tiendas de barrio por WhatsApp: el modelo lee mensajes mixtos en hindi, inglés o kannada, los contrasta con el catálogo del comercio y propone un borrador de pedido que el tendero aprueba antes de escribir. Es adecuado porque separa la interpretación del lenguaje de la escritura en el sistema.
- Verificación de tamaños de empaque en distribución y mayoristas: antes del despacho, el modelo convierte cajas, petis y boris a unidades base usando el empaque del SKU seleccionado, lo que reduce errores de cantidad entre comercios con empaques distintos.
- Previsualización de líneas de pedido para vendedores en ONDC y usuarios de Tally: el README menciona exportaciones de vista previa construidas según el formato publicado (no probadas en vivo), útiles para integrar el borrador en flujos contables.
- Despliegue local en tiendas gubernamentales o con requisitos de privacidad: el modelo puede ejecutarse en local con el adaptador y mantener el proceso de aprobación humana, sin enviar datos de pedidos a servicios externos.
- Revisión asistida de pedidos en back office: el CLI de revisión muestra el borrador antiguo, el propuesto, los totales en unidades base y la diferencia; en una simulación histórica sobre 100 borradores nuevos, la revisión asistida tocó 293 líneas frente a 556 de una reconstrucción manual completa.
- Integración en pipelines de desarrolladores: el paquete incluye extras opcionales `server` (FastAPI) e `inference` (dependencias de modelo local), lo que permite exponer el borrador como servicio y aplicar las comprobaciones de Guard v3.5 antes de cualquier escritura.
- Detección de mensajes no comerciales: el modelo descarta mensajes que no son pedidos (`reject`), lo que evita contaminar el borrador con conversación irrelevante en canales mixtos.

## Benchmarks y rendimiento

| Prueba (ambos modelos tras la misma comprobación de seguridad) | OrderPatch-4B | Qwen3.5-4B sin entrenar |
|---|---:|---:|
| 300 casos sellados, escritos de forma independiente y abiertos una sola vez | 230 correctos (76,7 %), 4 ediciones erróneas | 28 correctos (9,3 %), 1 edición errónea |
| OrderBench-IN, 1.500 casos | 1.312 correctos (87,5 %), 6 ediciones erróneas | 47 correctos (3,1 %), 1 edición errónea |

El README indica además que el adaptador superó 8 de 10 grupos de tienda en el conjunto sellado, frente a 0 del base. En la demo grabada con vLLM sobre 8 mensajes sintéticos, las fusiones 7+10 y 7+9 produjeron grabaciones idénticas byte a byte (SHA-256 51fd043e...e295f18) y coincidieron en 8/8 decisiones; esa cifra solo comprueba el tipo de decisión. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 0,2 GB; el modelo base Qwen3.5-4B requiere memoria adicional según precisión y cuantización. El README menciona una simulación realizada con base en 4 bits.
- GPU recomendadas: no disponible. Por el tamaño del base (4B), cabría esperar ejecución en GPU de consumo, pero la información proporcionada no lo confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el README menciona vLLM para la grabación de la demo, además de un servidor FastAPI opcional (`server`) y dependencias de inferencia local (`inference`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. No se midieron tiempos humanos ni resultados de comerciantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en OrderBench-IN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrderPatch-4B (adaptador sobre Qwen3.5-4B) | Base 4B; adaptador de 0,2 GB | No disponible | 87,5 % (1.312/1.500) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-4B sin entrenar | 4B | No disponible | 3,1 % (47/1.500) | No disponible en la información | Hugging Face |
| Otros modelos de comprensión de pedidos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a su propio modelo base. No se han identificado en la información disponible alternativas de la misma categoría (comprensión de pedidos con salida estructurada multilingüe para comercio minorista indio).

## Limitaciones y advertencias

- Riesgo de ediciones erróneas: el modelo produjo 4 ediciones incorrectas en 300 casos sellados y 6 en 1.500 casos de OrderBench-IN, incluso con la comprobación de seguridad activada. Por eso el README exige aprobación humana antes de cualquier escritura.
- En una simulación con la fusión 7+9 sobre 100 borradores nuevos, aceptar las 85 propuestas ejecutables sin correcciones dejó 46 líneas erróneas en 16 borradores y 15 borradores sin resolver. No se midieron tiempos humanos ni resultados reales de comerciantes.
- Idioma de las preguntas: en la demo, las dos preguntas de aclaración para mensajes Hinglish salieron en kannada. El README advierte de comprobar el idioma del comprador antes de enviar una pregunta.
- Un ítem sin resolver bloquea todo el turno; el borrador antiguo se conserva ante una retención o una respuesta inválida.
- Las vistas previas de Tally, ONDC y GST se construyen según el formato publicado, pero no se han probado en vivo.
- El modo imagen es experimental.
- El modelo no fija precios, no procesa pagos ni cursa pedidos; cualquier uso que exija esas funciones queda fuera de su alcance.
- No hay información sobre sesgos conocidos, límites de contexto ni restricciones comerciales adicionales más allá de la licencia Apache 2.0.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aioas/orderpatch-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación del CLI de revisión: ruta `evidence/README.md#review-a-proposed-edit` dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
