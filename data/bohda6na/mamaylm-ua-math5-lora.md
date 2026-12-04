# bohda6na/mamaylm-ua-math5-lora

## Resumen

MamayLM-ua-math5-lora es un adaptador LoRA entrenado mediante SFT sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4 mil millones de parametros ajustada para ucraniano. Lo desarrolla el usuario bohda6na en el contexto de un proyecto academico (HW4 de la asignatura de Inteligencia Artificial de la UCU, 2026) vinculado a la competicion de Kaggle "Ukrainian School Math with Small LLMs". El objetivo concreto es mejorar la resolucion de problemas de matematicas escolares de quinto curso en ucraniano: aritmetica, fracciones decimales y ordinarias, MCD/mcm, redondeo, ecuaciones, unidades, porcentajes, medias y problemas de enunciado.

El adaptador no modifica la arquitectura del modelo base (un transformer tipo Gemma 3 con atencion y ventana de contexto propias de la familia), sino que anade pesos de bajo rango sobre las capas lineales de la parte linguistica. Se entrena con QLoRA en 4 bits NF4, con rango r=16, alpha=32 y dropout de 0,05, durante 2 epocas sobre 2132 ejemplos derivados de 1099 problemas. Es relevante porque demuestra un flujo de auto-destilacion con verificacion programatica para especializar un modelo pequeno en un dominio educativo muy concreto y en un idioma de recursos limitados, con un coste de entrenamiento de una sola GPU T4.

El repositorio pesa 0,2 GB y contiene unicamente los pesos del adaptador (formato safetensors via PEFT), no los pesos fusionados. La licencia heredada es la de Gemma Terms of Use. El modelo es de nicho: no aspira a uso general, sino a resolver con precision problemas de un curriculum escolar ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre capas lineales del bloque linguistico |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors de precision completa; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (adaptador PEFT); se menciona una variante `merged` con pesos fusionados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de la familia Gemma 3 de 4B parametros ajustado para ucraniano por INSAIT-Institute. El entrenamiento usa QLoRA: la base se carga cuantizada en 4 bits NF4, y se entrenan adaptadores LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales de la parte linguistica del modelo. Se realizan 2 epocas con learning rate 0,0002, batch efectivo de 16, longitud maxima de 640 tokens, calculo en fp16 y la perdida se aplica solo sobre la respuesta. Todo el entrenamiento se ejecuta en una unica GPU T4 con semilla 42.

Los datos se construyen por auto-destilacion con verificacion. La fuente son exclusivamente los 1126 problemas de la particion `train_pool` del `train.csv` de la competicion; la validacion (400) y el test no se usan. Para cada problema, la propia modelo base genera 4 muestras con cadena de pensamiento (temperatura 0,8); si ninguna es correcta, se generan 8 muestras adicionales con few-shot a partir de soluciones verificadas de la misma habilidad (temperatura 0,9). Se filtran las soluciones cuya respuesta final coincide con la respuesta dorada del `train.csv`, se comprueba por codigo toda igualdad aritmetica simple del tipo `a∘b=c` presente en el texto, se deduplican y se limita a 2 soluciones por problema (3 en los dificiles). El resultado son 2132 ejemplos a partir de 1099 problemas. No se emplean modelos cerrados, copias externas de datos ni problemas sinteticos.

## Capacidades

- Resolucion de problemas de matematicas de nivel de quinto curso en ucraniano: aritmetica, fracciones decimales y ordinarias, MCD y mcm, redondeo, ecuaciones sencillas, conversion de unidades, porcentajes, medias y problemas de enunciado.
- Generacion de cadenas de razonamiento (CoT) en ucraniano con formato de respuesta final `Відповідь: <numero>`.
- Ajuste fino por instrucciones sobre el comportamiento del modelo base, que conserva las capacidades generales de Gemma 3 4B IT en la medida en que el adaptador no las degrade.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado especificamente para este adaptador; heredado del base solo de forma generica.
- Capacidades multilingues: limitadas al ucraniano segun la model card; no se documenta cobertura de otros idiomas.
- Capacidad especial: ninguna adicional (sin vision, audio ni modo thinking explicito).

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el modelo puede resolver paso a paso problemas de quinto curso y mostrar la cadena de razonamiento, util para plataformas educativas que necesiten explicaciones en ucraniano.
- Generacion de ejercicios resueltos para docentes: dado un enunciado, produce una solucion con formato de respuesta final verificable, que puede usarse como plantilla o como correccion automatica.
- Evaluacion automatica de respuestas de alumnos: comparando la respuesta final extraida con la solucion del modelo, siempre con supervision humana dado el riesgo de error aritmetico.
- Investigacion en adaptacion linguistica de bajo coste: sirve como caso de estudio reproducible de QLoRA y auto-destilacion con verificacion programatica sobre una GPU T4.
- Punto de partida para fine-tuning en otros dominios educativos ucranianos: la receta (LoRA r=16, 2 epocas, filtros por verificacion) es reutilizable para asignaturas o niveles distintos.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre una base de 4B, puede servirse en infraestructura modesta mediante transformers o vLLM con los pesos fusionados.
- Experimentacion academica y comparativas de metodos de destilacion: permite medir la mejora de un adaptador frente a la base con y sin few-shot en un conjunto de validacion fijo.

## Benchmarks y rendimiento

La model card incluye una tabla de validacion sobre 400 problemas de `train.csv` con split fijo, pero la fila correspondiente a este adaptador figura como "TODO", es decir, sin resultado publicado. Los unicos datos disponibles son los de la base:

| Configuracion | Accuracy |
|---|---|
| Base MamayLM, cot (greedy) | 0,830 |
| Base MamayLM, fewcot | 0,918 |
| Esta modelo, cot (greedy) | No disponible (marcado como TODO) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre una base de 4B, el requisito es el de la base (aproximadamente 8-9 GB en fp16, menos con cuantizacion de 4 bits, aunque no se documentan cifras oficiales).
- GPU recomendadas: no documentadas; el entrenamiento se realizo en una unica T4, lo que sugiere que la inferencia cabe en GPUs de gama media.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de la base (4B) y el uso de una T4 para entrenar; no se confirma con cifras.
- Opciones de despliegue: la model card menciona cargar la variante `merged` en vLLM o transformers, o el `adapter` via PEFT sobre la base. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador, por lo que la comparativa se limita a caracteristicas estructurales. Las alternativas mas directas son el propio modelo base sin adaptar y otras variantes de Gemma 3 4B.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| bohda6na/mamaylm-ua-math5-lora | Adaptador sobre base 4B | No disponible | Gemma Terms of Use | LoRA SFT para matematicas de 5 curso en ucraniano |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | Gemma Terms of Use | Base instructiva en ucraniano |
| Gemma 3 4B IT (original) | 4B | No disponible | Gemma Terms of Use | Modelo general multilingue de Google |

No se conocen otros adaptadores publicos equivalentes para matematicas escolares en ucraniano en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para problemas de nivel de quinto curso; su rendimiento fuera de ese dominio no esta evaluado.
- Puede cometer errores aritmeticos en operaciones con numeros de varias cifras, segun advierte la propia model card.
- Las respuestas deben verificarse; no es adecuado para uso autonomo sin supervision en contextos de evaluacion.
- El rendimiento del adaptador no esta publicado (la tabla de validacion queda en "TODO"), por lo que no puede confirmarse que mejore a la base.
- El idioma cubierto es unicamente el ucraniano; no se documenta soporte de otros idiomas.
- La licencia es la Gemma Terms of Use, que impone restricciones de uso comercial y de redistribucion; debe revisarse antes de cualquier despliegue productivo.
- El repositorio contiene solo el adaptador (0,2 GB); para usarlo hay que descargar la base por separado y aplicar PEFT o fusionar los pesos.
- Riesgo de sesgo y alucinacion: no documentado especificamente, pero inherente a un modelo de 4B entrenado sobre un conjunto pequeno y sintetico (2132 ejemplos).
- El proyecto es academico y no cuenta con descargas ni validacion externa (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohda6na/mamaylm-ua-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Competicion de referencia: Kaggle "Ukrainian School Math with Small LLMs" (no se proporciona URL directa en la informacion disponible)
- Paper o blog del adaptador: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
