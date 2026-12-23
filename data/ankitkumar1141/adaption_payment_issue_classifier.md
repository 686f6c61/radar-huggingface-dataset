# Ankitkumar1141/adaption_payment_issue_classifier

## Resumen

BhashaRoute AI v2 es un adaptador LoRA de rango 16 y alpha 32, entrenado sobre el modelo base Qwen/Qwen3.5-2B (2.000 millones de parametros), que clasifica quejas de pago ficticias en ingles, hindi y hinglish romanizado para asignarlas a una cola de soporte humano. El autor es Ankitkumar1141 y el artefacto se publica como repositorio PEFT con pesos safetensors en FP16 de aproximadamente 0,1 GB, separado del modelo base.

El adaptador resuelve una tarea concreta de enrutamiento de tickets: dado un texto de reclamacion, devuelve una de seis etiquetas (access, duplicate, recipient_missing, refund, review, unauthorized) con una generacion corta y codiciosa de como maximo 12 tokens nuevos. Su relevancia actual radica en que demuestra un flujo de ajuste fino ligero (LoRA con pesos base congelados, entrenamiento en computo gratuito de Kaggle) aplicado a clasificacion multilingue de bajo coste, con un salto medido en deteccion de transacciones no autorizadas del 60 % al 97,5 % entre v1 y v2.

Se trata de un modelo experimental y acotado: el propio autor advierte de que los datos son sinteticos, las etiquetas no se verificaron de forma independiente y cada sugerencia debe pasar por revision humana. No accede a cuentas bancarias, no verifica fraude ni inicia transacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B; rango 16, alpha 32 |
| Parametros totales | No disponible (pesos base de 2B separados del adaptador; el repo del adaptador ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 safetensors en el adaptador; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles, hindi y hinglish romanizado (metadatos: en, hi, fr) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (PEFT/LoRA), FP16; SHA-256 del adaptador: 7f18b6f5a0f6e6896cd69e2c1d40df6210d7d79170fda1d9d5a98b3f99bf3425 |
| Modelo base | Qwen/Qwen3.5-2B, revision 15852e8c16360a2fea060d615a32b45270f8a8fc |
| Libreria | peft |
| Pipeline | text-classification |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre Qwen3.5-2B, un transformer de 2.000 millones de parametros. Los pesos base permanecen congelados y solo se entrenan las matrices de bajo rango del adaptador. La inferencia se plantea con el tokenizador del modelo base, su plantilla de chat, el modo de razonamiento desactivado, un prompt de generacion y decodificacion codiciosa limitada a 12 tokens nuevos; el prompt de sistema se suministra en el fichero prompt.txt del repositorio.

El entrenamiento parte de un checkpoint original entrenado con 1.116 ejemplos ficticios adaptados. La version 2 continua el ajuste sobre 144 ejemplos sinteticos dirigidos mas 72 ejemplos de replay procedentes de los datos semilla originales. Se realizo una sola pasada, con 36 lotes de seis ejemplos, optimizador AdamW con tasa de aprendizaje 0,00004 y recorte de gradiente a 1. Solo las posiciones de etiqueta del asistente y del token de fin contribuyen a la perdida. El entrenamiento y la evaluacion se ejecutaron en computo gratuito de Kaggle, y la publicacion inicial de v2 se hizo mediante ocho commits de fichero unico en la rama main.

## Capacidades

- Clasificacion de quejas de pago en seis categorias: access (problemas de inicio de sesion), duplicate (cargo repetido por una compra pretendida), recipient_missing (debito sin abono al destinatario), refund (reembolso o reversa ausente), review (solicitud resuelta, ambigua o no relacionada) y unauthorized (el remitente disputa haber autorizado una transaccion).
- Enrutamiento a cola de soporte humano a partir de texto libre de una sola reclamacion.
- Multilingue limitado a ingles, hindi y hinglish romanizado.
- Generacion corta y determinista (decodificacion codiciosa, maximo 12 tokens nuevos), pensada para salida de etiqueta controlada.
- Modo de razonamiento del modelo base desactivado durante la inferencia.
- No soporta tool calling, uso de agentes, vision, audio ni razonamiento multi-paso documentado.
- No accede a cuentas bancarias, no verifica fraude ni inicia transacciones.

## Casos de uso

- Triaje de tickets de soporte: el adaptador recibe el texto de una reclamacion y devuelve una etiqueta que enruta el caso a la cola adecuada, reduciendo la clasificacion manual de primer nivel en volumenes altos de tickets.
- Deteccion prioritaria de transacciones no autorizadas: con una recall medida del 97,5 % en el conjunto de evaluacion, el modelo puede marcar casos de disputa de autorizacion para revision humana inmediata en lugar de encolarlos en el flujo general.
- Soporte multilingue para mercados de India: al cubrir ingles, hindi e hinglish romanizado, permite clasificar reclamaciones escritas en mezcla de idiomas sin traduccion previa.
- Revision de reembolsos y reversas: la etiqueta refund aisla casos de reembolsos ausentes para asignarlos a un equipo especializado en disputas con comercios.
- Filtrado previo en formularios de atencion al cliente: integrado como paso intermedio, descarta solicitudes ambiguas o no relacionadas con la etiqueta review antes de crear un ticket.
- Prototipado de bajo coste: al ser un adaptador LoRA de 0,1 GB sobre un base de 2B, permite experimentar con clasificacion de dominio en una sola GPU de consumo y desplegar el adaptador junto al base con PEFT.
- Auditoria de calidad de enrutamiento: con salidas de 12 tokens y decodificacion codiciosa, los resultados son reproducibles y faciles de registrar para comparar contra decisiones humanas.

## Benchmarks y rendimiento

Los datos publicados comparan v1 y v2 sobre quejas sinteticas; las cifras reflejan conjuntamente cambios de modelo y de prompt.

| Metrica | v1 | v2 |
|---|---:|---:|
| Precision en test fresco (54 casos) | 85,19 % (46/54) | 92,59 % (50/54) |
| Precision global en 240 casos | 81,25 % (195/240) | 93,75 % (225/240) |
| Recall en deteccion de transacciones no autorizadas | 60 % (24/40) | 97,5 % (39/40) |
| Falsos positivos en las otras 200 quejas | 5 | 10 |

Los 54 casos frescos se reservaron para la comparacion final; los otros 186 se usaron para desarrollo y seleccion de modelo. Las etiquetas sinteticas no se verificaron de forma independiente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,1 GB en FP16 y el modelo base Qwen3.5-2B requiere aproximadamente 4-5 GB en FP16, cifra estimada y no confirmada en la informacion proporcionada.
- GPU recomendadas: no disponibles; por tamano del base (2B) es viable en GPU de consumo con suficiente VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas en FP16, y con menos si se cuantiza el base (no documentado).
- Opciones de despliegue: PEFT sobre transformers con el modelo base fijado en la revision indicada; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BhashaRoute AI v2 (adaptador sobre Qwen3.5-2B) | Base 2B + LoRA r16 | No disponible | 93,75 % en 240 casos sinteticos; recall 97,5 % en no autorizadas | other | Hugging Face, 60 descargas, 1 like |
| Alternativas de clasificacion multilingue | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Datos y etiquetas sinteticos: las etiquetas no se verificaron de forma independiente, por lo que las metricas pueden no trasladarse a reclamaciones reales.
- Falsos positivos: v2 marca 10 de las 200 quejas no relacionadas con transacciones no autorizadas, frente a 5 en v1; cada alerta requiere revision humana.
- Alcance muy restringido: solo clasifica quejas de pago ficticias en seis categorias; no es un asistente general ni un sistema antifraude.
- Multilingue limitado: ingles, hindi y hinglish romanizado; los metadatos incluyen fr, pero la model card no documenta evaluacion en frances.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de produccion.
- Dependencia del prompt: las cifras de v2 mezclan cambios de modelo y de prompt; usar prompt.txt como mensaje de sistema es parte del procedimiento documentado.
- Requiere revision humana obligatoria segun el propio autor, para cada sugerencia.
- No accede a cuentas, no verifica fraude ni inicia transacciones; cualquier uso que asuma esas funciones es incorrecto.
- Riesgo de alucinacion en la etiqueta si la entrada se aleja del dominio de entrenamiento; el autor recomienda enviar respuestas inesperadas a revision humana.
- Contexto maximo no documentado; no se recomienda para entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ankitkumar1141/adaption_payment_issue_classifier
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision del base indicada: 15852e8c16360a2fea060d615a32b45270f8a8fc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
