# kitty1901/trapcheck-0.6b

## Resumen

TrapCheck 0.6B es un modelo de deteccion de estafas desarrollado por kitty1901, disponible en Hugging Face. Se trata de un ajuste fino LoRA sobre Qwen3-0.6B de Qwen, orientado a clasificar mensajes de SMS y WhatsApp como potenciales fraudes, con especial foco en el ecosistema indio de pagos UPI. El modelo recibe un mensaje y devuelve un veredicto estructurado en JSON con un nivel de riesgo (0-100), el tipo de estafa de una taxonomia de 10 familias, las senales de alerta detectadas y una accion recomendada.

El problema que resuelve es la deteccion automatizada de fraude por mensajeria, un vector de ataque muy extendido en India (caducidad falsa de KYC, "digital arrest", suplantacion de companias electricas, loterias fraudulentas, apps de prestamos con chantaje, etc.). Su relevancia radica en su tamano reducido (596 millones de parametros), que permite desplegarlo en hardware modesto, y en su diseno orientado a minimizar falsos positivos en mensajes benignos, algo critico para que los usuarios no ignoren las alertas.

Es un modelo conversacional de generacion de texto entrenado con 1.729 ejemplos en ingles y hinglish (semillas manuales mas aumentacion mediante parrafos del modelo base). La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), adaptador LoRA |
| Parametros totales | 596.049.920 (596 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors) |
| Idiomas soportados | ingles, hindi (con foco en hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer causal compacto de la familia Qwen3, al que se aplica un adaptador LoRA (low-rank adaptation). Esto significa que los pesos base permanecen congelados y solo se entrenan matrices de bajo rango, lo que reduce drasticamente el coste de entrenamiento y el tamano del delta de pesos. El pipeline es de text-generation con formato conversacional (chat template): el system prompt instruye al modelo para responder unicamente con el veredicto JSON.

El conjunto de entrenamiento consta de 1.729 ejemplos construidos sobre 69 mensajes semilla curados a mano, ampliados mediante aumentacion sintetica generada con parafreas del propio modelo base. La taxonomia cubre 10 familias de estafa: caducidad falsa de KYC, "digital arrest", corte de suministro electrico, loteria/KBC, chantaje por apps de prestamos, ofertas de trabajo falsas, mensajeria/aduanas, recoleccion de OTP, consejos de trading y devoluciones fiscales/subvenciones. El entrenamiento se realizo en una sesion gratuita de Kaggle con una T4, lo que indica un proceso ligero y reproducible. No hay indicios de RLHF ni DPO; se trata de un fine-tune supervisado convencional.

Una decision de diseno destacable es la ponderacion de la tasa de falsos positivos en mensajes benignos (benign-FPR) como metrica principal: el autor argumenta que un detector que marca mensajes legitimos de OTP bancario entrena a los usuarios a ignorar las advertencias, por lo que prioriza la precision sobre el recall bruto.

## Capacidades

- Clasificacion de mensajes SMS y WhatsApp como fraudulentos o benignos, con salida JSON estructurada: `{"risk": 0-100, "scam_type": <familia|null>, "red_flags": [...], "action": "..."}`.
- Deteccion de 10 familias concretas de estafa del ecosistema indio (KYC falso, digital arrest, corte electrico, loteria/KBC, apps de prestamos, empleo falso, mensajeria/aduanas, OTP, trading, devoluciones fiscales).
- Comprension de hinglish (mezcla de hindi e ingles), idioma habitual en el fraude por mensajeria en India.
- Generacion de texto conversacional heredada de Qwen3-0.6B, aunque el fine-tune lo especializa en el veredicto JSON.
- No hay evidencia de capacidades de vision, audio, tool calling ni modos de razonamiento extendido; el modelo no esta documentado para esos usos.

## Casos de uso

- Filtrado de SMS en apps de mensajeria: integracion en apps de SMS o WhatsApp Business para marcar automaticamente mensajes con riesgo alto antes de que el usuario los lea, aprovechando que el modelo cabe en un movil o en un servidor pequeno.
- Lineas de ayuda antifraude: un chatbot de soporte para bancos o fintechs que analice mensajes reenviados por usuarios y devuelva un veredicto inmediato con accion recomendada, gracias a la salida JSON directamente consumible.
- Triaje en equipos de fraud ops: preclasificacion de reportes de clientes en plataformas de pagos UPI, reduciendo la carga manual de analistas al priorizar los casos con risk alto.
- Investigacion en seguridad: base ligera para investigadores que estudien patrones de fraude en hinglish, con taxonomia documentada y harness de evaluacion reutilizable (`src/evaluate.py`).
- Prototipado rapido de productos antifraude: al ser un LoRA de 0,6B entrenado en una T4 gratuita, es un punto de partida barato para startups que quieran validar un detector antes de invertir en modelos mayores.
- Educacion y concienciacion: generacion de ejemplos etiquetados de estafas tipicas para campanas de alfabetizacion digital, usando las familias de la taxonomia como catalogo.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas, con una advertencia explicita: se calculan sobre los 69 mensajes semilla, que son tambien la base del corpus de entrenamiento, por lo que miden la validez del pipeline de extremo a extremo pero estan infladas por memorizacion; no son numeros de generalizacion.

| Metrica | Valor | Nota |
|---|---|---|
| AUC | 1,0 | Sobre semillas incluidas en el entrenamiento |
| Falsos positivos en benignos (benign-FPR) | 0,0 | Sobre semillas incluidas en el entrenamiento |
| Macro-F1 por tipo de estafa | 1,0 | Sobre semillas incluidas en el entrenamiento |

No existen numeros de evaluacion en conjunto held-out (variantes no vistas ni trafico en vivo); el autor lo señala como trabajo de la siguiente iteracion.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1,5-2 GB en FP16/BF16 para los 596 M de parametros, mas el overhead del runtime; en un LoRA cargado sobre la base, el total es similar. Con cuantizacion de 4 bits (no publicada en el repo) cabria por debajo de 1 GB, aunque no hay pesos cuantizados oficiales.
- GPUs recomendadas: cualquier GPU moderna de consumo es mas que suficiente; el entrenamiento se realizo en una NVIDIA T4 (16 GB) en Kaggle, por lo que la inferencia es trivialmente asequible en hardware equivalente o inferior.
- Consumer GPUs: cabe con holgura en una RTX 3060, RTX 4060 o superior; incluso en portatiles con GPU de 4 GB. No requiere A100 ni H100.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card con `AutoModelForCausalLM` y chat template); en teoria compatible con herramientas del ecosistema Qwen3 como llama.cpp u Ollama si se exporta a GGUF, aunque el repo no publica ese formato. El autor ofrece una demo en vivo desplegada en Cloudflare Workers: https://trapcheck.krithidps2003.workers.dev
- Latencia y throughput: no disponibles; dada la carga ligera del modelo, se espera latencia baja, pero no hay medidas publicadas.

## Comparativa con modelos similares

No se han publicado comparativas directas contra otros detectores de estafa. Como referencia de categoria (modelos base de tamano comparable, sin el fine-tune antifraude):

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| TrapCheck 0.6B (Qwen3-0.6B + LoRA) | 596 M | no disponible | Deteccion de estafas SMS/WhatsApp en ingles y hinglish | Apache 2.0 |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | Uso general, chat | Apache 2.0 |
| Alternativas especializadas en deteccion de fraude en hinglish | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables publicos de deteccion de estafas UPI/hinglish con taxonomia documentada; la comparacion mas util es con su propio modelo base.

## Limitaciones y advertencias

- Las metricas publicadas (AUC 1,0, FPR 0,0, macro-F1 1,0) estan calculadas sobre datos de entrenamiento y no reflejan rendimiento real en generalizacion; no deben usarse para justificar despliegues en produccion sin evaluacion independiente.
- El corpus es pequeno: 69 semillas manuales y 1.729 ejemplos sinteticos, lo que limita la cobertura de variantes de estafa emergentes y estilos de redaccion no vistos.
- La aumentacion sintetica se genero con el propio modelo base, lo que puede introducir sesgos de estilo y sobreajuste al vocabulario del generador.
- Riesgo de alucinacion tipico de LLM: el modelo podria inventar red flags o familias de estafa no presentes en el mensaje, especialmente fuera de su taxonomia de 10 familias.
- Cobertura geografica y linguistica acotada: taxonomia centrada en India y UPI; su rendimiento en estafas de otras regiones o en hindi puro (frente a hinglish) no esta documentado.
- Los falsos negativos en variantes nuevas de estafa son el riesgo operativo principal; el diseno prioriza minimizar falsos positivos, lo que puede reducir recall en trafico real.
- Licencia Apache 2.0: sin restricciones de uso comercial, pero el modelo hereda las limitaciones de Qwen3-0.6B; conviene revisar los terminos del modelo base para redistribucion.
- Para produccion se recomienda usar el harness de evaluacion (`src/evaluate.py`) sobre trafico real antes de cualquier despliegue que afecte a decisiones que impacten a usuarios.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/kitty1901/trapcheck-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Demo en vivo: https://trapcheck.krithidps2003.workers.dev
