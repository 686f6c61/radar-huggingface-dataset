# Alandesuu/deberta-v3-scam-sms

## Resumen

DeBERTa-v3 scam SMS es un clasificador binario de mensajes SMS en ingles que distingue entre "scam" (estafa) y "safe" (seguro). Lo desarrolla Alandesuu como proyecto de curso universitario (ISOM5160, Python for Business) y parte del modelo base MoritzLaurer/deberta-v3-base-zeroshot-v2.0, un DeBERTa-v3-base ajustado originalmente para clasificacion zero-shot. El escenario de referencia es el equipo antifraude de un operador movil britanico que triaja los mensajes reenviados al numero de reporte 7726.

El modelo resuelve un problema acotado pero real: la deteccion automatica de SMS fraudulentos, un vector de ataque frecuente contra usuarios de telefonia movil. Con 184,4 millones de parametros y una ventana de 128 tokens por mensaje, esta disenado para inferencia ligera en CPU, con un coste medido de 40,4 ms por mensaje. Su relevancia practica es limitada por su naturaleza de prototipo docente: el propio autor lo describe como "teaching prototype, not a production fraud filter".

A diferencia de un modelo generativo, aqui no hay razonamiento ni generacion de texto: es un transformer encoder de clasificacion de secuencias. Su interes tecnico esta en la comparacion documentada frente al modelo base zero-shot, que pasa de 73,6% a 96,1% de exactitud tras el ajuste fino, y en las advertencias explicitas sobre calibracion y sesgos de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificacion de secuencias |
| Parametros totales | 184.423.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por mensaje (limite de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Etiquetas | 0 = safe, 1 = scam |
| Modelo base | MoritzLaurer/deberta-v3-base-zeroshot-v2.0 |
| Dataset de entrenamiento | rasheq/scam-shield-sms (CC BY 4.0) |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v3-base (encoder transformer con atencion disentangled y embeddings de posicion relativos) al que se le anade una cabeza de clasificacion binaria. Se inicializa desde MoritzLaurer/deberta-v3-base-zeroshot-v2.0, que ya estaba ajustado para clasificacion zero-shot, y se reentrena sobre el dataset rasheq/scam-shield-sms. El autor filtra las filas etiquetadas como spam y conserva solo scam y safe.

Los datos de entrenamiento son 26.756 mensajes (15.492 scam y 11.264 safe), de los cuales 11.485 son reales y el resto fueron escritos, generados o traducidos automaticamente por el autor del dataset. La validacion (1.354 mensajes) y el test (1.396) usan solo mensajes reales de los splits del dataset, tras eliminar near-duplicates con el entrenamiento (80% o mas de palabras compartidas) y reservar 30 mensajes de validacion para pruebas en vivo. El ajuste fino duro 3 epochs, learning rate 2e-05, batch size 16, weight decay 0,01, warm-up ratio 0,1, maximo 128 tokens, precision mixta bf16 sobre una NVIDIA GeForce RTX 4070 Laptop GPU (12,4 minutos). Se conservo el epoch 3 por mejor exactitud de validacion.

No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un encoder de clasificacion, no aplican. La innovacion practica es el preprocesado con placeholders (`<URL>`, `<NUMBER>`, `<PHONE_NUMBER>`, `<EMAIL_ADDRESS>`) para normalizar datos personales antes de clasificar.

## Capacidades

- Clasificacion binaria de texto SMS en ingles: scam frente a safe.
- Deteccion de patrones tipicos de fraude: enlaces sospechosos, solicitudes de pago, suplantacion de identidad.
- Inferencia ligera en CPU (40,4 ms por mensaje de mediana en el test).
- Salida con score de confianza por etiqueta (no calibrado; ver limitaciones).
- Normalizacion mediante placeholders de URL, numeros, telefonos y correos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No soporta vision, audio ni modo thinking.
- Multilingue: no; solo ingles.

## Casos de uso

- Triaje de mensajes reportados por clientes: el modelo clasifica los SMS reenviados al numero de reporte (7726 en Reino Unido) y prioriza los marcados como scam para revision humana, con un umbral de confianza que deriva los casos dudosos a un analista.
- Filtro previo en pasarelas SMS: integrado como paso de clasificacion antes de la entrega, descarta mensajes entrantes con alta probabilidad de fraude; su coste de 40 ms en CPU permite desplegarlo en servidores sin GPU.
- Enriquecimiento de datasets de fraude: etiquetado automatico de grandes volumenes de SMS historicos para construir corpus de entrenamiento o analisis forense.
- Modulo educativo o de demostracion: el modelo sirve como ejemplo reproducible de ajuste fino de un encoder para tareas de clasificacion en cursos y talleres, con metricas y configuracion documentadas.
- Alerta en aplicaciones de mensajeria: plugin que marca mensajes sospechosos en el cliente antes de que el usuario interactue con el enlace.
- Investigacion sobre sesgos de dominio: su documentada diferencia entre mensajes reales antiguos y estafas recientes lo convierte en un caso de estudio util para medir atajos espurios en clasificadores de texto.
- Prototipado rapido de un pipeline antifraude: al cargarse con `transformers.pipeline` en CPU, permite validar la viabilidad de un sistema de deteccion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (1.396 SMS reales), segun la model card:

| Modelo | Exactitud | Recall de scam | Tasa de falsos positivos | ms CPU por mensaje |
|---|---|---|---|---|
| Base zero-shot (MoritzLaurer/deberta-v3-base-zeroshot-v2.0) | 73,6% | 91,3% | 59,4% | 87,5 |
| Este modelo (fine-tuned) | 96,1% | 96,5% | 4,5% | 40,4 |

Evolucion por epoch en validacion:

| Epoch | Exactitud val | Recall scam val | Tasa FP val | Perdida val |
|---|---|---|---|---|
| 1 | 96,5% | 97,5% | 5,4% | 0,117 |
| 2 | 96,9% | 97,8% | 4,7% | 0,119 |
| 3 | 97,3% | 98,3% | 4,7% | 0,151 |

Con la regla de revision humana a confianza 0,99, 77 mensajes de test (5,5%) se derivan a un analista; sobre los decididos automaticamente la exactitud es 97,9% y la tasa de falsos positivos 2,2%. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (184 M de parametros), aproximadamente 0,4 GB en bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el entrenamiento se hizo en una RTX 4070 Laptop (12,4 minutos para 3 epochs).
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor mide 40,4 ms por mensaje en CPU.
- Opciones de despliegue: `transformers.pipeline` (referencia en la model card), vLLM no aplica de forma nativa a encoders de clasificacion, TGI soporta clasificacion de texto, ONNX Runtime y TorchScript para optimizacion en produccion.
- Latencia y throughput: 40,4 ms por mensaje en CPU (mediana sobre 300 mensajes); el modelo base zero-shot tarda 87,5 ms, por lo que el ajuste fino tambien reduce el coste a la mitad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en test | Licencia | Notas |
|---|---|---|---|---|---|
| Alandesuu/deberta-v3-scam-sms | 184 M | 128 tokens | 96,1% | no disponible | Especializado en SMS scam/safe, solo ingles |
| MoritzLaurer/deberta-v3-base-zeroshot-v2.0 | 184 M | 512 tokens | 73,6% (en este test) | no disponible | Base zero-shot generico; mucho mas falsos positivos en esta tarea |
| Clasificadores de spam SMS genericos (p. ej. ajustes sobre UCI SMS Spam) | variable | variable | no disponible | variable | Habitualmente distinguen spam/ham, no scam/safe; no comparables directamente |

No se dispone de datos publicados de otros clasificadores especificos de scam SMS en la informacion proporcionada para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Prototipo docente: el autor lo declara explicitamente como no apto para produccion y no respaldado por ningun operador movil.
- Falsos positivos en mensajes legitimos modernos: el 51,7% de los 29 mensajes de servicio del test (codigos de un solo uso, recibos de pago) se clasifican como scam.
- Sesgo de dominio y periodo: la mayoria de los mensajes genuinos del test son chats personales de principios de la decada de 2010, mientras que las estafas son recientes; parte de la exactitud puede deberse a esa diferencia de estilo y epoca y no a senales reales de fraude.
- Cobertura geografica: las estafas provienen de varios paises y pocas son del Reino Unido, por lo que no se ha medido la exactitud solo en UK.
- Etiquetas ruidosas: algunos ejemplos del dataset parecen mal etiquetados (por ejemplo, avisos oficiales de fraude marcados como scam).
- Calibracion deficiente: el 94,5% de los mensajes de test reciben confianza de 0,99 o superior; la perdida de validacion subio en el ultimo epoch pese a mejorar la exactitud, senal de sobreconfianza. El score debe leerse como senal de ranking, no como probabilidad calibrada.
- Solo ingles: no soporta otros idiomas y la ventana de 128 tokens trunca mensajes largos.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si el riesgo de clasificaciones erroneas con alta confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alandesuu/deberta-v3-scam-sms
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-base-zeroshot-v2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/rasheq/scam-shield-sms
