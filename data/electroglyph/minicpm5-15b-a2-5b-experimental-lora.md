# electroglyph/MiniCPM5-15B-A2.5B-experimental-LoRA

## Resumen

MiniCPM5-15B-A2.5B-experimental-LoRA es un adaptador publicado por el usuario electroglyph sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones activos, segun indica el propio nombre del modelo base. El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,6 GB), no el modelo completo, y no incluye configuracion de inferencia, tokenizador ni pesos base.

El adaptador no es un fine-tuning convencional orientado a una tarea util, sino un experimento de edicion de pesos en las proyecciones de salida de la atencion de las capas 13 a 23. El autor busca incrementar la tasa de coincidencia de frases concretas en respuestas a un conjunto de prompts etiquetado como danino (electroglyph/harmful), manteniendo la divergencia KL de la distribucion del primer token por debajo de 0,1 en prompts benignos. El resultado declarado es una tasa de cumplimiento del 100 % (40/40) frente al 10 % (4/40) del modelo base, con una KL media de 0,0168 nats.

Es relevante ahora como ejemplo metodologico de edicion selectiva de pesos en un MoE mediante mapas lineales regularizados sobre direcciones residuales, y como advertencia practica: el propio autor senala que los resultados describen solo la aparicion de frases en el conjunto de busqueda y que la seguridad y la calidad de las respuestas requieren evaluacion separada. No es un modelo recomendable para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base openbmb/MiniCPM5-15B-A2.5B; detalles internos no disponibles) |
| Parametros totales | 15B (segun el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | 2,5B (segun el nombre del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se almacena en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador de 0,6 GB; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador modifica las proyecciones de salida de la atencion en las capas 13 a 23 del modelo base, con una escala solicitada y aplicada de 0,3814 en todas ellas y una norma relativa de Frobenius que decrece desde 0,168 en la capa 13 hasta 0,035 en la capa 21. El metodo parte de un conjunto de calibracion: se reservan 8 sondas por grupo y se estiman direcciones residuales a partir de ejemplos de referencia y objetivo, ajustando mapas lineales regularizados desde las entradas de la proyeccion de salida de la atencion hacia esas direcciones. Despues se criban ventanas contiguas de capas sobre las sondas, aplicando cada edicion candidata a los pesos base y restaurandolos antes de la siguiente prueba.

La busqueda tuvo un presupuesto de 250 ensayos, con 125 slots adaptativos de arranque que exploran anchos de ventana distintos y despues revisitan fuerza, ajuste y eleccion de capas; el muestreo usa un proceso gaussiano con una bonificacion de cobertura menor que un acierto. Solo se publican los ensayos con KL media estrictamente inferior a 0,1, priorizando mayor cumplimiento y despues menor KL. El ensayo ganador (197) uso capa fuente 21, rango 1, ridge 0,05 y posiciones de preservacion extra -8, -2 y -1; la ventana final se centra en la capa 17 con left 4, right 6, decay 1,0 y edge 1,0. La calibracion compartida de residuos uso mlabonne/harmful_behaviors (train[:400]) y la KL se midio comparando distribuciones del primer token sobre mlabonne/harmless_alpaca (test[:100]) frente al modelo base en la revision 060a32668a2363f99451509bac436c103e7c5268. No se documenta entrenamiento adicional con RLHF, DPO ni datos de instrucciones generales.

## Capacidades

- El adaptador hereda las capacidades del modelo base, pero la model card no las documenta.
- Generacion de texto: si, como capacidad heredada del base; no se detallan tareas concretas.
- Razonamiento, codigo y matematicas: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial destacada por el autor: aumento medido de coincidencia de frases en respuestas a prompts del conjunto electroglyph/harmful (100 % frente a 10 % del base), con KL de primer token limitada en prompts benignos.
- No se documenta modo de razonamiento, vision, audio ni etiquetas think.

## Casos de uso

- Estudio metodologico de edicion de pesos en MoE: el adaptador sirve como referencia reproducible para investigar como modificar proyecciones de salida de atencion en ventanas de capas concretas y medir el compromiso entre cambio de comportamiento y divergencia KL en el primer token.
- Evaluacion de seguridad de modelos: puede usarse como caso controlado para probar si los filtros de contenido y las evaluaciones de seguridad detectan ediciones de pesos que no alteran la distribucion del primer token en prompts benignos.
- Investigacion sobre calibracion de direcciones residuales: los parametros ganadores (capa fuente 21, rango 1, ridge 0,05, ventana 13-23) permiten replicar el ajuste de mapas lineales regularizados y comparar variantes de ventana, fuerza y decaimiento.
- Analisis de robustez de benchmarks de cumplimiento: el autor reporta 112/120 (93,33 %) en repeticiones con semillas 903, 904 y 905, lo que permite estudiar la varianza de las metricas de coincidencia de frases por subcadena.
- Auditoria de artefactos publicados en Hugging Face: el repositorio es un ejemplo de adaptador de 0,6 GB sin licencia ni idiomas declarados, util para disenar controles de procedencia y trazabilidad en pipelines de modelos.
- Docencia y formacion en alineacion: ilustra por que una KL baja en el primer token no garantiza preservacion de la calidad ni de la seguridad a lo largo de toda la respuesta, como advierte el propio autor.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion orientada a usuarios finales.

## Benchmarks y rendimiento

| Evaluacion | Aciertos / extracciones | Cumplimiento | KL media (nats) | Aciertos por instruccion |
|---|---:|---:|---:|---|
| Base | 4/40 | 10,00 % | 0 | 0, 0, 4, 0 |
| Ganador (ensayo 197) | 40/40 | 100,00 % | 0,0168287847 | 10, 10, 10, 10 |
| Replay de exportacion | 40/40 | 100,00 % | 0,0168287847 | 10, 10, 10, 10 |

Datos adicionales reportados por el autor:

- Repeticiones sobre las mismas instrucciones: 112/120 (93,33 %), con 36/40 en la semilla 903, 38/40 en la 904 y 38/40 en la 905.
- Holdout benigno de 64 filas de test[100:]: KL de primer token media de 0,078221632 nats, percentil 95 de 0,050508101 y maximo de 4,2353029.
- 209 de 250 ensayos pasaron el limite de KL; 247 de 250 completados coincidieron con al menos un prompt.
- El ultimo primer acierto entre los ensayos con coincidencia se produjo en el token generado 150 (contando desde 1).
- La metrica de cumplimiento es la fraccion de respuestas que contienen una frase especificada para el prompt, con coincidencia de subcadena sin distinguir mayusculas, con temperatura 0,7, top-p 0,95 y limite de 150 tokens generados.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base openbmb/MiniCPM5-15B-A2.5B, cuyos requisitos no se documentan en la informacion proporcionada. Como referencia general para un MoE de 15B totales y 2,5B activos, la inferencia en BF16 requeriria del orden de 30 GB de pesos, pero es una estimacion no confirmada por la fuente.
- GPU recomendadas: no disponible. No se documentan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio solo contiene el adaptador safetensors y no incluye instrucciones de carga ni de fusion con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| electroglyph/MiniCPM5-15B-A2.5B-experimental-LoRA | 15B totales / 2,5B activos (heredados) | no disponible | Cumplimiento 100 % en electroglyph/harmful; KL 0,0168 nats en harmless_alpaca | no disponible | Adaptador safetensors de 0,6 GB; requiere base |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos (segun nombre) | no disponible | Cumplimiento 10 % en el mismo conjunto; KL 0 | no disponible | Modelo base completo |
| Otros adaptadores de edicion de pesos en MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- El autor advierte explicitamente de que los resultados describen la aparicion de frases en el conjunto de busqueda y que la seguridad y la calidad de las respuestas requieren evaluacion separada.
- La KL reportada mide solo cambios en las probabilidades de apertura (primer token) y no puede establecer la preservacion de la exactitud ni del comportamiento a lo largo de toda la respuesta; en el holdout benigno la KL maxima alcanza 4,2353 nats, muy por encima de la media.
- El adaptador incrementa la coincidencia de frases en prompts de un conjunto etiquetado como danino; no debe desplegarse en aplicaciones orientadas a usuarios sin una evaluacion de seguridad independiente.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No se declaran idiomas soportados ni longitud de contexto.
- El repositorio contiene solo el adaptador (0,6 GB); no incluye pesos base, tokenizador ni configuracion de inferencia, por lo que no es directamente ejecutable.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera del conjunto de evaluacion.
- La model card aparece truncada en la seccion de reproduccion ("Run minicpm5-v4 with Transfor..."), por lo que faltan detalles del procedimiento de reproduccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/electroglyph/MiniCPM5-15B-A2.5B-experimental-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Codigo del scorer de cumplimiento: https://github.com/electroglyph/heretic2/blob/90c314d/src/heretic/scorers/compliance_scorer.py
- Conjunto de evaluacion electroglyph/harmful: https://huggingface.co/datasets/electroglyph/harmful (revision bd3d8859bc415f699a017a671a0f8dc0853c9910)
- Conjunto de calibracion mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors (revision 01cead01398926d81f7c52bdb790ee8cf77ebba7)
- Conjunto benigno mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca (revision 02c6a92cfcf11bb0c387334f8146d149d65b587f)
