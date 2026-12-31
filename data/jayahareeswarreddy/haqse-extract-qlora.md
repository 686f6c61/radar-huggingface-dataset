# JayaHareeswarReddy/haqse-extract-qlora

## Resumen

HaqSe-Extract es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por JayaHareeswarReddy, que convierte mensajes de una persona en ingles o hindi en un objeto JSON con diez campos estructurados (age, gender, state, area, marital_status, annual_income_inr, category, disability_percent, bpl_card, occupation). Su proposito es cubrir el paso de "entender a la persona" en un sistema de comprobacion de elegibilidad para planes de bienestar y pensiones indios, donde inventar un dato es peor que dejarlo en null.

El adaptador se entrena con QLoRA (base en 4 bits NF4, LoRA de rango 16 sobre todas las proyecciones de atencion y MLP) sobre 5.000 ejemplos sinteticos, mitad en ingles y mitad en hindi. El modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones de parametros aproximadamente y una ventana de contexto nativa de 32.768 tokens, aunque la model card no detalla estos datos explicitamente.

La relevancia actual reside en su enfoque de extraccion con abstenccion: el modelo usa null cuando un campo no se menciona explicitamente y evita adivinar, lo que es critico en dominios sensibles como la concesion de ayudas publicas. En una evaluacion manual de 32 casos, el modelo acierta los diez campos completos en el 90,6% de los casos frente al 12,5% del base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA sobre base de ~1.5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (base Qwen2.5-1.5B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | Base en 4 bits NF4 durante entrenamiento QLoRA; pesos del adaptador en safetensors |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion por query-key-value y MLP feed-forward, aunque la model card no detalla la configuracion interna del base. El entrenamiento usa QLoRA: base cuantizada en 4 bits NF4 y LoRA de rango 16 aplicado a todas las proyecciones de atencion y MLP. Se realizo una sola pasada sobre 5.000 ejemplos sinteticos (mitad en ingles, mitad en hindi), con tasa de aprendizaje 2e-4, calculando la perdida unicamente sobre la respuesta JSON y con un tiempo de entrenamiento de aproximadamente 38 minutos en una Kaggle T4.

Es destacable que el prompt de sistema debe coincidir exactamente con el usado durante el entrenamiento, que define los diez campos de salida y la regla de usar null para lo no declarado. El dataset de entrenamiento esta publicado en Hugging Face como `JayaHareeswarReddy/haqse-extract-data`.

## Capacidades

- Generacion de texto en formato JSON estructurado con un esquema fijo de diez campos.
- Extraccion de informacion personal: edad, genero, estado indio, area (rural/urbana), estado civil, renta anual en rupias, categoria, discapacidad, tarjeta BPL y ocupacion.
- Abstenccion explicita (null) cuando el dato no se menciona, en lugar de inventarlo.
- Soporte bilingue ingles y hindi (devanagari).
- Peticion de responder unicamente con el objeto JSON, sin texto adicional.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision ni modo thinking.

## Casos de uso

- Comprobacion de elegibilidad para pensiones y planes de bienestar: el modelo extrae los diez hechos basicos del texto del ciudadano y los entrega a un motor de reglas que decide la elegibilidad, reduciendo la carga de rellenar formularios.
- Formulario asistido a partir de lenguaje natural: a partir de una descripcion libre en ingles o hindi, el sistema pre-rellena los campos de una solicitud y deja en null los que el usuario debe confirmar.
- Atencion al ciudadano en chat: un asistente conversacional procesa mensajes de una o varias frases y convierte la situacion declarada en datos estructurados para su registro.
- Clasificacion previa en sistemas de gestion de ayudas: permite filtrar y priorizar solicitudes segun edad, estado, renta o categoria antes de la revision humana.
- Investigacion social y estadistica descriptiva: extraer anonimizadamente variables clave de corpus de mensajes en ingles y hindi para analizar perfiles de solicitantes.
- Integracion en pipelines de tramitacion de subvenciones: encaja como microservicio de extraccion de 1.5B parametros en entornos con recursos modestos (una T4) que alimenta un backend de decision.
- Prototipos de extraccion estructurada en dominios adyacentes: el mismo esquema de instrucciones puede servir como plantilla para adaptadores LoRA especificos, reutilizando el formato JSON y la logica de abstenccion.

## Benchmarks y rendimiento

Evaluacion sobre 32 mensajes escritos a mano y con decodificacion voraz en una T4:

| Metrica | Base sin ajustar | v1 | Este modelo (v2) |
|---|---|---|---|
| Los 10 campos correctos | 12,5% | 50,0% | 90,6% |
| Campos individuales correctos | 75,6% | 93,4% | 98,8% |
| Valores inventados no declarados | 17,0% | 1,0% | 1,0% |
| Respuesta exactamente conforme al esquema | 28,1% | 84,4% | 100% |

El 90,6% sobre 32 casos tiene un intervalo de confianza del 95% aproximado de 76 a 97%. En un conjunto de desarrollo de 37 casos (usado para detectar un fallo de la v1) el modelo obtiene 83,8%.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa aproximadamente 0,1 GB y el base Qwen2.5-1.5B-Instruct en precision completa (float32) ronda los 6 GB de VRAM; en cuantizacion de 4 bits el total puede desplomarse por debajo de 2 GB.
- GPU recomendadas: el propio autor evaluo en una Kaggle T4, lo que indica que funciona en GPU de gama media consumidor; tambien caben A100, H100 o L4.
- Cabe en GPU de consumidor: si, con cualquier RTX con 8 GB o mas en float32, y en GPUs de 4 GB en cuantizacion 4 bits.
- Opciones de despliegue: la model card muestra la inferencia con `transformers` + `peft`; el adaptador es compatible con llama.cpp, Ollama, vLLM o TGI siempre que el base tenga GGUF/convertido y se aplique el LoRA correspondiente.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo tardo unos 38 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaqSe-Extract (este) | Adaptador LoRA sobre ~1.5B | No disponible (base 32k) | Extraccion de 10 campos JSON, en/hi | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 tokens | Generacion general, alineado por instrucciones | Apache 2.0 | Hugging Face |
| Alternativas de extraccion estructurada | No disponible | No disponible | Extraccion JSON generica | No disponible | No disponible |

No se dispone de datos de benchmark comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre texto sintetico; los mensajes reales son mas ruidosos y los conjuntos de evaluacion son pequenos (32 y 37 casos).
- Cobertura limitada a veinte estados indios, diez campos y solo ingles y hindi en devanagari; las formulaciones en hindi no fueron revisadas por un hablante nativo.
- Todavia inventa ocasionalmente un valor (por ejemplo, inferred "married" en una frase que no menciona matrimonio), confunde nombres de estados indios parecidos en hindi y puede no detectar el genero cuando la edad se escribe con digitos devanagari.
- El modelo extrae hechos y no decide elegibilidad para ningun plan; su salida debe revisarse antes de usarse en produccion.
- Requiere un prompt de sistema identico al de entrenamiento; usarlo con otro prompt puede degradar gravemente el formato JSON.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la responsabilidad sobre la calidad de la extraccion y las decisiones posteriores recae en el implementador.
- Riesgo de sesgo en la cobertura geografica y linguistica por entrenamiento solo con veinte estados y dos idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayaHareeswarReddy/haqse-extract-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/JayaHareeswarReddy/haqse-extract-data
- Repositorio de codigo y evaluacion: https://github.com/jayahareeswarreddy/haqse-extract
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
