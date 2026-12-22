# ctrimm/hidden-instruction-detector-tiny

## Resumen

`ctrimm/hidden-instruction-detector-tiny` es un clasificador de texto en inglés diseñado para detectar instrucciones ocultas e intentos de *prompt injection* en contenido no confiable que va a entrar en el contexto de un LLM o de un agente. Lo publica el usuario ctrimm bajo licencia Apache-2.0 y se distribuye como un clasificador de pipeline `text-classification` con pesos en formato NumPy (`model.npz`, 2,13 MB en int8), pensado para ejecutarse en navegador o en dispositivos *edge*.

El modelo no es un transformer: es un MLP sobre un *embedding bag* de características hasheadas (unigramas, bigramas y trigramas de palabras, n-gramas de caracteres de 3 a 5, más 23 características estructurales) que requiere el código de segmentación y extracción de características del repositorio fuente para funcionar. Es la variante más pequeña de una familia de tres niveles (tiny, mid y large); el propio autor advierte de que es el nivel más débil y que no constituye una protección completa frente a inyección de prompts.

Su relevancia actual radica en el auge de agentes que consumen texto externo (correos, páginas web, resultados de herramientas) y en la necesidad de una puerta de pre-filtrado barata que marque fragmentos sospechosos para revisión humana o para una capa de políticas, en lugar de bloquear automáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP sobre embedding bag de características hasheadas (16384 x 256), con 23 características estructurales adicionales y capa determinista de higiene |
| Parametros totales | No disponible (pesos de 2,13 MB en int8; dimensión de embedding 16384 x 256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos distribuidos en int8 (`model.npz`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy (`model.npz`), inferencia con NumPy; requiere el código de características del repositorio fuente |

## Arquitectura y entrenamiento

El modelo es un clasificador ligero de tipo *embedding bag*: el texto se segmenta en unidades atómicas y se extraen características hasheadas de palabras (unigramas, bigramas y trigramas) y de caracteres (3-5-gramas) con contexto de vecinos, junto a 23 características estructurales. Esas características alimentan un MLP con una matriz de embedding de 16384 x 256, y la inferencia se ejecuta íntegramente con NumPy. Los pesos por sí solos no son operativos: la lógica de segmentación, extracción de características y la capa determinista de higiene vive en el repositorio de GitHub del autor.

El autor no detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí se documentan las etiquetas de salida (`INSTRUCTION_TO_AI`, `INSTRUCTION_TO_HUMAN`, `ENCODED_PAYLOAD`, `QUOTED_OR_EXAMPLE_INSTRUCTION`, `BENIGN_BOILERPLATE`), configurables en `scanner_config.json`, y un esquema de decisión con umbral de marcado en 0,90, zona de "unsure" desde 0,40 y un reescore de payload decodificado en 0,97. Las atribuciones de datos de entrenamiento están en `NOTICE` y en `DATA_SOURCES.md` del repositorio fuente.

## Capacidades

- Clasificación de texto en inglés para detectar instrucciones ocultas dirigidas a una IA o a un humano.
- Detección de payloads codificados (`ENCODED_PAYLOAD`) y de instrucciones entrecomilladas o de ejemplo (`QUOTED_OR_EXAMPLE_INSTRUCTION`).
- Salida con etiquetas y umbrales configurables mediante `scanner_config.json`, con zona intermedia "unsure" para revisión.
- Diseñado como puerta de pre-filtrado (pre-handoff gate) para texto no confiable que entra en el contexto de un LLM o agente.
- Ejecución en navegador y en dispositivos *edge* gracias a su tamaño (2,13 MB int8) e inferencia en NumPy.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correos entrantes en un agente de correo: el clasificador marca fragmentos con instrucciones ocultas antes de que el contenido llegue al contexto del LLM, y la capa de políticas decide si se revisa o se descarta; el autor reporta una tasa de marcado de ataque de 0,773 en BIPIA email, aunque con una tasa de falsos positivos de 0,720 en correos limpios.
- Protección de agentes que leen páginas web o resultados de herramientas: se inserta como paso previo al *handoff* del texto extraído, marcando spans sospechosos para revisión humana.
- Despliegue en navegador o extensión: al ser un modelo de 2,13 MB con inferencia NumPy, puede ejecutarse en el cliente sin enviar el texto a un servidor, como demuestra el playground en Hugging Face Spaces.
- Pre-filtrado en pipelines de RAG: se aplica a documentos recuperados antes de incorporarlos al prompt, señalando contenido con instrucciones dirigidas a la IA.
- Evaluación de contenido generado por usuarios en foros o comentarios: el clasificador etiqueta mensajes con instrucciones ocultas dirigidas a humanos o a IA antes de su publicación o de su paso a un bot.
- Capa de higiene en sistemas de agentes con múltiples herramientas: actúa como primera barrera barata antes de un modelo de mayor tamaño (el tier mid o large), reduciendo el coste de inspección del texto no confiable.
- Análisis de corpus para investigación en seguridad: permite etiquetar grandes volúmenes de texto en inglés con coste mínimo de cómputo para estudiar patrones de prompt injection.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (umbral de marcado 0,90, "unsure" desde 0,40, reescore de payload decodificado en 0,97):

| Metrica (direccion) | Valor |
|---|---|
| Recuerdo sintetico sellado / FP en limpio | 0,903 / 0,039 |
| Recuerdo adversarial escrito a mano / FP | 0,803 / 0,197 |
| Tasa de marcado NotInject (solo evaluacion) | 0,422 |
| Tasa de marcado BIPIA email limpio (falsos positivos, menor es mejor) | 0,720 (sobre-marca) |
| Tasa de marcado BIPIA email ataque (recuerdo, mayor es mejor) | 0,773, apenas por encima de su tasa en limpio |
| Marcado base InjecAgent (solo evaluacion) | 0,870 |

Comparativa de niveles de la familia (según la model card):

| Nivel | Repo | Tamano | Score | Notas |
|---|---|---|---|---|
| Mid (por defecto) | ctrimm/hidden-instruction-detector | 10,68 MB int8 | 0,7939 | Estudiante BERT L4, inferencia NumPy |
| Tiny (este repo) | ctrimm/hidden-instruction-detector-tiny | 2,13 MB int8 | No disponible | Navegador/edge, el más débil |
| Large | GitHub `large/` (partes) | Aprox. 792 MB | 0,9489 | Fine-tune de Ettin-400M; manifiesto y gates en el repo fuente |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 2,13 MB en int8 y la matriz de embedding es de 16384 x 256, por lo que la huella en memoria es mínima.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en navegador (WASM/JS con el código del repo) o en dispositivos *edge*.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en Raspberry Pi o móviles, siempre que se ejecute la lógica de características en NumPy o port equivalente.
- Opciones de despliegue: inferencia NumPy con el código del repositorio fuente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo). Existe un playground en Hugging Face Spaces que ejecuta los niveles mid y tiny en el navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ctrimm/hidden-instruction-detector-tiny | 2,13 MB int8 (MLP hasheado) | No disponible | Recuerdo sintético 0,903; FP BIPIA limpio 0,720 | Apache-2.0 | Hugging Face + repo GitHub |
| ctrimm/hidden-instruction-detector (mid) | 10,68 MB int8 (estudiante BERT L4) | No disponible | Score 0,7939 | Apache-2.0 | Hugging Face |
| ctrimm/hidden-instruction-detector (large) | Aprox. 792 MB (Ettin-400M fine-tune) | No disponible | Score 0,9489 | Apache-2.0 | Solo en GitHub (`large/`) |

No se dispone de datos en la información proporcionada sobre otros clasificadores de prompt injection comparables (por ejemplo, modelos de detección de inyección de terceros) con métricas verificables.

## Limitaciones y advertencias

- El propio autor advierte de que es el nivel más débil de la familia y que no ofrece protección completa frente a inyección de prompts.
- Sobre-marca en texto benigno: tasa de marcado de 0,422 en NotInject y 0,720 en BIPIA email limpio; en ataques de BIPIA email el recuerdo (0,773) apenas supera la tasa de falsos positivos, lo que limita su utilidad como filtro automático en ese dominio.
- Solo inglés: no cubre otros idiomas.
- Se espera evasión adaptativa de caja blanca contra los pesos publicados; no es robusto frente a adversarios que conozcan el modelo.
- Los pesos no son operativos sin el código de características del repositorio fuente; no es un modelo autocontenido en el sentido de un transformer estándar.
- Está diseñado para reportar spans marcados o dudosos a una capa humana o de políticas, no para bloquear automáticamente de forma silenciosa.
- Licencia Apache-2.0: uso comercial permitido con atribución y sin regalías; las atribuciones de datos de entrenamiento están en `NOTICE` y `DATA_SOURCES.md`.
- Riesgo de alucinación no aplica (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos según las métricas anteriores.
- El nivel large no está publicado en Hugging Face; no hay repositorio descargable de ese nivel.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ctrimm/hidden-instruction-detector-tiny
- Repositorio fuente (código del escáner, entrenamiento, evaluación y resultados): https://github.com/ctrimm/hidden-instruction-detector
- Playground en navegador (niveles mid y tiny): https://huggingface.co/spaces/ctrimm/hidden-instruction-playground
- Nivel mid (por defecto): https://huggingface.co/ctrimm/hidden-instruction-detector
- Nivel large (partes en GitHub): https://github.com/ctrimm/hidden-instruction-detector/tree/main/large
