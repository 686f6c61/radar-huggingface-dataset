# adhipatya03/naukrishield-tiny

## Resumen

NaukriShield-Tiny es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por el usuario adhipatya03, especializado en la deteccion de ofertas de empleo fraudulentas (scam detection) en el contexto del mercado laboral indio. El modelo recibe el texto de una oferta de trabajo recibida por WhatsApp, Telegram, SMS o correo electronico y devuelve un objeto JSON estructurado con un veredicto (`SCAM`, `VERIFY_FIRST` o `LIKELY_GENUINE`), el tipo de fraude, las senales de alerta detectadas, una explicacion en el mismo idioma que la oferta y recomendaciones de actuacion.

El problema que aborda es el fraude laboral en India, donde las ofertas falsas suelen solicitar tasas de registro, depositos por material o recargas de tareas prepagadas, o piden datos sensibles como Aadhaar, PAN y OTP antes de cualquier entrevista. La mayoria de las victimas son buscadores de empleo primerizos que leen estos mensajes en hindi, hinglish o lenguas regionales. El modelo esta disenado para ejecutarse en un portatil o dispositivo de gama movil, de modo que los mensajes privados del usuario no abandonen su dispositivo.

Con 4B parametros (adaptador LoRA de 0,2 GB), soporte para seis idiomas (ingles, hindi, bengali, tamil, telugu y marathi) y una licencia Apache 2.0, el modelo logra en el conjunto de prueba publicado una precision de veredicto del 93,8 %, superando al modelo base Qwen3.5-4B zero-shot (82,5 %) y a una referencia de Qwen3.5-397B (92,5 %) con un tamano aproximadamente 100 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer) |
| Parametros totales | 4B (modelo base); adaptador LoRA de 0,2 GB en repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, bn, ta, te, mr (ingles, hindi, bengali, tamil, telugu, marathi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el modelo base Qwen3.5-4B mediante el pipeline Adaption (Adaptive Data + AutoScientist). El proceso de construccion partio de 60 ofertas de empleo semilla etiquetadas manualmente en ingles, hinglish e hindi, con completions generadas a partir de las etiquetas para que cada explicacion estuviera fundamentada en los codigos de senales de alerta. Un pase de `datasets.adapt` genero 3.000 filas similares, definio una politica con las reglas de etiquetado, el esquema JSON, la regla de "mismo idioma que la oferta", la instruccion de no pedir nunca al usuario que pague y la referencia a la linea de ayuda 1930 para fraudes, y tradujo cada semilla a hindi, bengali, tamil, telugu y marathi. Un segundo pase de `datasets.translate` cubrio una parte de las filas expandidas.

El control de calidad incluyo una evaluacion con rubrica personalizada (`datasets.custom_evals`) que comparo las filas originales con las adaptadas (puntuacion media de 5,6 sobre 10 en 99 filas muestreadas), exploracion visual del conjunto adaptado en la aplicacion Adaption (balance de veredictos por idioma, senales de alerta mas frecuentes, filas con discrepancia entre senales y veredicto) y limpieza exigiendo que cada fila parseara como JSON valido. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con salida estructurada en JSON: veredicto, tipo de fraude, senales de alerta, explicacion y siguientes pasos.
- Clasificacion de ofertas de empleo en tres categorias: `SCAM`, `VERIFY_FIRST` y `LIKELY_GENUINE`.
- Deteccion de 12 codigos de senales de alerta: `ADVANCE_FEE`, `FREE_EMAIL_DOMAIN`, `DOMAIN_MISMATCH`, `BRAND_IMPERSONATION`, `UNREALISTIC_PAY`, `NO_INTERVIEW`, `URGENCY`, `TASK_PREPAY`, `SENSITIVE_DATA_EARLY`, `SHORT_OR_ODD_LINK`, `CHAT_ONLY_CONTACT` y `OVERSEAS_VISA_FEE`.
- Identificacion de tipos de fraude: `registration_fee`, `task_prepaid`, `fake_offer_letter`, `data_entry_deposit`, `overseas_job`, `identity_harvest` y `none`.
- Generacion de explicaciones en el mismo idioma y alfabeto que la oferta (100 % de acierto en el conjunto de prueba).
- Capacidades multilingues en seis idiomas: ingles, hindi, bengali, tamil, telugu y marathi, incluyendo hinglish.
- Recomendacion de acciones seguras, incluyendo la referencia a cybercrime.gov.in y la linea de ayuda 1930 para casos de fraude.
- Restriccion de seguridad integrada: el modelo no indica al usuario que pague en ningun caso.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de ofertas de empleo en aplicaciones de mensajeria: el modelo puede analizar el texto de una oferta recibida por WhatsApp, Telegram o SMS y devolver un veredicto JSON con explicacion en el idioma del usuario, integrándose en un bot que reenvia la respuesta al buscador de empleo antes de que este responda al reclutador.
- Proteccion de buscadores de empleo primerizos en zonas rurales: al ejecutarse en un dispositivo de gama movil o portatil, el modelo permite analizar ofertas localmente sin enviar mensajes privados a servidores externos, algo relevante en regiones con conectividad limitada y lenguas regionales.
- Moderacion en portales de empleo: los reclutadores o plataformas pueden usar el modelo para clasificar automaticamente ofertas publicadas y marcar como `SCAM` o `VERIFY_FIRST` aquellas con senales como `ADVANCE_FEE`, `TASK_PREPAY` o `SENSITIVE_DATA_EARLY`.
- Deteccion de fraude en atencion al cliente bancaria o de telecomunicaciones: un operador puede integrar el modelo en su flujo de soporte para evaluar ofertas de empleo que los clientes reportan como sospechosas y ofrecer recomendaciones de actuacion inmediatas.
- Generacion de alertas de seguridad ciudadana: organismos o ONG pueden procesar lotes de ofertas reportadas para identificar patrones de fraude (`overseas_job`, `identity_harvest`, `brand_impersonation`) y generar estadisticas por idioma y region.
- Formacion y concienciacion: el modelo puede servir como herramienta educativa que explica, en el idioma del usuario, por que una oferta concreta presenta senales de alerta, ayudando a formar a buscadores de empleo en la identificacion de fraudes.
- Integracion en pipelines de analisis de datos: la salida JSON estructurada con codigos de senales de alerta permite alimentar sistemas de scoring de riesgo o dashboards de fraude sin necesidad de postprocesado complejo.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba reservado (80 ofertas en ingles, hinglish, hindi, bengali, tamil, marathi y telugu, con eliminacion de solapamiento por Jaccard de 5-gramas de caracteres > 0,5):

| Sistema | Precision veredicto | Macro-F1 | Recall de scam | Falsa alarma en genuinas | F1 de senales | JSON valido | Mismo idioma |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-397B zero-shot (referencia, ~100x mayor) | 0.925 | 0.902 | 1.0 | 0.0 | 0.87 | 1.0 | 0.988 |
| Baseline de reglas (NaukriShield original) | 0.80 | 0.791 | 0.775 | 0.105 | 0.695 | 1.0 | 0.637 |
| Qwen3.5-4B base zero-shot | 0.825 | 0.796 | 0.975 | 0.0 | 0.751 | 0.988 | 0.962 |
| NaukriShield-Tiny (este modelo) | 0.938 | 0.978 | 0.875 | 0.0 | 0.807 | 0.938 | 1.0 |

Precision por idioma:

| Idioma | Base 4B | NaukriShield-Tiny |
|---|---:|---:|
| Ingles | 0.882 | 1.0 |
| Hindi | 0.615 | 1.0 |
| Hinglish | 0.882 | 1.0 |
| Marathi | 1.0 | 1.0 |
| Bengali | 0.75 | 0.75 |
| Tamil | 0.75 | 0.5 |
| Telugu | 0.75 | 0.5 |

En la comparacion head-to-head de AutoScientist, el modelo ajustado supero a Qwen3.5-4B base en el 73,5 % de las comparaciones juzgadas (mejor de 3 iteraciones). Las caidas en tamil y telugu se atribuyen a truncamiento en el limite de 400 tokens de salida, ya que los alfabetos indicos consumen mas tokens por palabra; las respuestas truncadas ya habian escrito el veredicto correcto `SCAM` antes del corte. Se recomienda permitir 700 o mas tokens nuevos para lenguas regionales. Bengali, tamil, telugu y marathi cuentan con solo 4 ofertas de prueba cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y el adaptador LoRA ocupa 0,2 GB en el repositorio. El autor indica que es lo bastante pequeno para ejecutarse en un portatil o dispositivo de gama movil.
- GPU recomendadas: no disponible. La evaluacion se realizo en una GPU Colab T4.
- Cabe en GPU de consumo: el autor afirma que puede ejecutarse en portatil o dispositivo de gama movil, pero no se especifican modelos concretos de GPU.
- Opciones de despliegue: no disponible. La libreria declarada es PEFT, por lo que requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador LoRA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision veredicto (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NaukriShield-Tiny | 4B (LoRA sobre Qwen3.5-4B) | no disponible | 0.938 | apache-2.0 | Hugging Face (adhipatya03/naukrishield-tiny) |
| Qwen3.5-4B base zero-shot | 4B | no disponible | 0.825 | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |
| Qwen3.5-397B zero-shot | 397B | no disponible | 0.925 | no disponible | no disponible |
| Baseline de reglas NaukriShield | N/A (regex) | N/A | 0.80 | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de truncamiento en lenguas regionales: con un limite de 400 tokens de salida, 5 de 80 respuestas (2 en tamil, 2 en telugu, 1 en bengali, todas scams) se cortaron, lo que reduce el recall de scam a 0,875 y el JSON valido a 0,938. Se recomienda configurar 700 o mas tokens nuevos para alfabetos indicos.
- Una de las respuestas truncadas entro en bucle sobre una palabra repetida.
- Conjunto de prueba pequeno para lenguas regionales: bengali, tamil, telugu y marathi tienen solo 4 ofertas cada uno, por lo que las metricas por idioma tienen alta varianza.
- El baseline de reglas se construyo con el conjunto de prueba a la vista, por lo que debe tratarse como un baseline optimista.
- La puntuacion de calidad del dataset adaptado es de 5,6 sobre 10 en 99 filas muestreadas, lo que indica margen de mejora en la calidad de los datos generados.
- El modelo esta especializado en ofertas de empleo fraudulentas en el contexto indio; su comportamiento fuera de ese dominio no esta documentado.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia para uso comercial; la licencia Apache 2.0 permite uso comercial.
- No se dispone de informacion sobre la longitud de contexto del modelo base ni sobre cuantizaciones disponibles.
- El modelo no debe usarse como unica fuente de decision en contextos legales o financieros; las recomendaciones de actuacion incluyen la referencia a cybercrime.gov.in y la linea 1930.

## Enlaces

- Hugging Face: https://huggingface.co/adhipatya03/naukrishield-tiny
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/adhipatya03/naukrishield-job-offers
- Notebook de evaluacion mencionado en la model card: `eval/kaggle_eval.ipynb` (no se proporciona URL)
- Resultados por oferta mencionados en la model card: `results/` (no se proporciona URL)
- Script de construccion del dataset mencionado en la model card: `scripts/build_dataset.py` (no se proporciona URL)
- Linea de ayuda para fraudes ciberneticos en India: cybercrime.gov.in / 1930
