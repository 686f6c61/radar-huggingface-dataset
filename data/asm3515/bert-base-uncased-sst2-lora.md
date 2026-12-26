# asm3515/bert-base-uncased-sst2-lora

## Resumen

`asm3515/bert-base-uncased-sst2-lora` es un adaptador LoRA de rango 8 sobre `google-bert/bert-base-uncased` para clasificacion binaria de sentimiento en frases de resenas de peliculas en ingles. Lo publica el investigador Ajinkya Shekhar More (autor principal del trabajo con Jonathan Rusert) como material reproducible de su tesis de master en Purdue University y del articulo presentado en IEEE SoutheastCon 2026 sobre si el ajuste fino eficiente en parametros introduce una mayor vulnerabilidad adversarial.

El adaptador se entrena sobre el split de entrenamiento de SST-2 (`stanfordnlp/sst2`) y declara en su model card una precision de 0,9117 y un Macro F1 de 0,9116 sobre el split de validacion (872 ejemplos). Su interes no es tanto el rendimiento absoluto, que es el esperable en BERT-base sobre SST-2, sino que sirve como punto de referencia empirico para estudiar robustez adversarial: el autor mide tasas de exito de ataque (TextFooler 94,8 %, TextBugger 70,2 %, BAE 68,0 %) y concluye que LoRA aguanta de forma comparable al ajuste fino completo en 54 comparaciones directas.

El repositorio ocupa 0,0 GB, acumula 3 descargas y 0 likes, y la ultima actualizacion data del 25 de diciembre de 2026. Es un artefacto de investigacion de nicho, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base-uncased (transformer encoder bidireccional) con adaptador LoRA de rango 8 |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base BERT-base-uncased tiene ~110 M; el adaptador LoRA solo anade una fraccion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en la evaluacion declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con alpha 32 y dropout 0,1 aplicado a las proyecciones `key`, `query` y `value` de `google-bert/bert-base-uncased`, configurado con `num_labels=2` para clasificacion de sentimiento (`LABEL_0` negativo, `LABEL_1` positivo). La carga se hace con `PeftModel.from_pretrained` sobre el modelo base y puede fusionarse con `merge_and_unload()` para obtener un modelo autonomo.

El entrenamiento usa 3 epocas, learning rate 5e-05, batch size 16, optimizador Adam y semilla 42 sobre SST-2. El registro de entrenamiento muestra perdida de validacion 0,2483 en la epoca 1 (accuracy 0,9128, F1 0,9148), 0,2577 en la epoca 2 (0,9083, 0,9109) y 0,2664 en la epoca 3 (0,9094, 0,9123), lo que indica sobreajuste progresivo a partir de la primera epoca; el autor advierte que el checkpoint guardado puede provenir de una epoca anterior a la ultima. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos.

La innovacion del trabajo no es arquitectonica sino metodologica: compara la robustez de LoRA frente a ajuste fino completo bajo ataques adversarios de nivel de caracter y palabra, y encuentra que en 54 pruebas cara a cara el ajuste fino completo gano 27, LoRA 26 y hubo un empate, con ataques fuertes rompiendo ambos enfoques.

## Capacidades

- Clasificacion de sentimiento binaria (negativo/positivo) sobre frases cortas en ingles, tipicamente resenas de peliculas.
- Inferencia directa sobre `AutoModelForSequenceClassification` con `num_labels=2`.
- Compatible con el ecosistema PEFT: carga mediante `PeftModel` y conversion a modelo fusionado con `merge_and_unload()`.
- Sin soporte de generacion de texto, tool calling, agentes, vision ni audio: es un clasificador discriminativo.
- No dispone de modo de razonamiento ni de etiquetas think.
- Multilingue: no; solo ingles segun los metadatos.

## Casos de uso

- Clasificacion de sentimiento en resenas de peliculas o productos en ingles: uso directo para etiquetar lotes de frases con `AutoModelForSequenceClassification`, adecuado por su tamano reducido (~110 M de parametros con el adaptador fusionado).
- Linea base de investigacion en robustez adversarial: reproducir los ataques TextFooler, TextBugger y BAE y comparar la caida de precision frente a un ajuste fino completo, que es el proposito original del autor.
- Docencia y experimentacion con PEFT: ejemplo minimo y autocontenido de como entrenar y desplegar un adaptador LoRA de rango 8 sobre un transformer encoder clasico.
- Generacion de datos sinteticos etiquetados: preetiquetar grandes volumenes de frases en ingles para entrenar posteriormente modelos mayores, aprovechando su bajo coste computacional.
- Filtrado de sentimiento en pipelines de analisis de opinion sobre contenido audiovisual, como paso previo a un sistema de agregacion de criticas.
- Evaluacion de tecnicas de defensa adversarial: emplear el adaptador como sujeto de prueba en estudios sobre cuantizacion, destilacion o defensas adversariales dentro de un entorno academico reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados por terceros, medidos en diciembre de 2026 sobre el split de validacion completo de SST-2, 872 ejemplos, texto truncado a 512 tokens):

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| SST-2 validation | 872 | 0,9117 | 0,9116 |

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 94,8 % |
| TextBugger | 70,2 % |
| BAE | 68,0 % |

Registro de entrenamiento por epoca:

| Training Loss | Epoca | Paso | Validation Loss | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|---|---|
| 0,3043 | 1,0 | 4210 | 0,2483 | 0,9128 | 0,9148 | 0,9107 | 0,9189 |
| 0,2494 | 2,0 | 8420 | 0,2577 | 0,9083 | 0,9109 | 0,9009 | 0,9212 |
| 0,1861 | 3,0 | 12630 | 0,2664 | 0,9094 | 0,9123 | 0,8993 | 0,9257 |

## Requisitos de hardware

- Inferencia en CPU es viable: el modelo fusionado ronda los ~110 M de parametros, equivalente a unos 440 MB en fp32, 220 MB en fp16 y del orden de 110 MB en cuantizacion de 8 bits.
- Los pesos del adaptador LoRA son minimos, pero debe cargarse igualmente `google-bert/bert-base-uncased` completo.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, 4060, 4090), en GPUs integradas e incluso en CPU en lotes pequenos.
- Opciones de despliegue: `transformers` con `peft` para carga directa; tras `merge_and_unload()` puede exportarse a ONNX, TorchScript o cuantizarse con las herramientas de `transformers`. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama no funcionan sin conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc. | Licencia | Notas |
|---|---|---|---|---|---|
| `asm3515/bert-base-uncased-sst2-lora` (este) | ~110 M base + LoRA rango 8 | 512 tokens | 0,9117 (declarado) | Apache 2.0 | Adaptador de investigacion sobre robustez adversarial |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Checkpoint de clasificacion SST-2 dentro del ecosistema TextAttack |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Alternativa mas ligera para el mismo pipeline |
| `google-bert/bert-base-uncased` (modelo base sin ajustar) | ~110 M | 512 tokens | No aplica (sin cabeza de clasificacion entrenada) | Apache 2.0 | Requisito obligatorio para cargar el adaptador |

## Limitaciones y advertencias

- Vulnerabilidad adversarial elevada y documentada: TextFooler exito del 94,8 %, TextBugger 70,2 % y BAE 68,0 %. El propio autor recomienda no usarlo donde alguien pueda intentar enganarlo sin proteccion adicional.
- Sobreajuste: la perdida de validacion empeora desde la epoca 1, y el checkpoint publicado puede no corresponder a la ultima epoca.
- Dominio estrecho: entrenado solo con frases en ingles de resenas de peliculas; se espera un rendimiento sensiblemente inferior en otros dominios o idiomas.
- No se ha auditado la equidad; no existen evaluaciones de sesgo publicadas.
- Es un artefacto de investigacion: autorreconocido como no verificado para produccion y con cero intervenciones de comunidad (0 likes, 3 descargas).
- El modelo necesita siempre el modelo base `google-bert/bert-base-uncased` para cargarse; no es un checkpoint autonomo salvo que se fusione.
- Los resultados declarados tienen `verified: false`; no han pasado por verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/bert-base-uncased-sst2-lora
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/sst2
- Articulo: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
