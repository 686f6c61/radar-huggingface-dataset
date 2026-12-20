# FataLabs/Fata-Action

## Resumen

Fata-Action es un modelo de clasificacion de texto desarrollado por Fata Research Labs (FataLabs) que actua como el modulo de prediccion de acciones dentro de FataDesk, un agente de escritorio local y experimental para Windows y Linux. Dado un comando del usuario y el arbol de accesibilidad de la ventana activa (AT-SPI en Linux, UI Automation en Windows), el modelo predice una accion de escritorio restringida: el elemento objetivo (siempre uno observado en la ventana), el tipo de accion, una decision (ejecutar, preguntar, abstenerse o confirmar), un nivel de riesgo y, en caso de escritura, el fragmento exacto de texto extraido del comando.

Se trata de un transformer encoder pequeno, de 8 capas, tamano oculto 384, 6 cabezas de atencion y 16.704.790 parametros, con una ventana de contexto de 512 tokens y tokenizador SentencePiece BPE de 6.000 tokens con byte fallback. El modelo se publica en formato ONNX (FP32) y PyTorch, bajo licencia Apache 2.0.

La relevancia actual del modelo reside en su enfoque: un clasificador compacto y determinista que sirve como capa de control para agentes de escritorio, disenado para operar en local y acompanado de guardas de seguridad obligatorias. No obstante, el propio autor lo marca como experimental (v0.1.0-experimental) y advierte de que no ha superado el gate de publicacion: las metricas proceden solo de datos sinteticos de plantilla y el rendimiento en interfaces reales no esta demostrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 8 capas, hidden size 384, 6 cabezas de atencion |
| Parametros totales | 16.704.790 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32 (ONNX y PyTorch); variante INT8 experimental de 17,5 MB no incluida en el repo |
| Idiomas soportados | Ingles e indonesio (etiquetas declaradas); las plantillas de entrenamiento cubren 50 locales sin auditoria de hablantes nativos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, 67.576.038 bytes) y PyTorch checkpoint (66.859.891 bytes); tokenizador SentencePiece (`.model` y `.vocab`) |

## Arquitectura y entrenamiento

Fata-Action es un transformer encoder de 8 capas con hidden size 384 y 6 cabezas de atencion, con 16.704.790 parametros. El tokenizador es SentencePiece BPE con vocabulario de 6.000 tokens y byte fallback. El modelo dispone de cinco cabezas: accion, decision, riesgo, element pointer (segment-pooled sobre el segmento serializado de cada elemento de accesibilidad) y text span (inicio y fin dentro de los tokens del comando).

El checkpoint publicado corresponde a la iteracion 4, entrenada en GPU. Los datos de entrenamiento no se han publicado y su composicion no se divulga. Las plantillas de entrenamiento cubren 50 locales con plantillas basicas, sin auditoria por hablantes nativos; el autor aclara explicitamente que esto no constituye una declaracion de soporte para 50 idiomas. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de acciones de escritorio restringidas a elementos observados en el arbol de accesibilidad de la ventana activa.
- Clasificacion de la accion a ejecutar (tipo de accion sobre el elemento objetivo).
- Decision de politica: ejecutar, preguntar, abstenerse o confirmar.
- Estimacion de nivel de riesgo de la accion.
- Element pointer: identificacion del elemento objetivo mediante segment pooling sobre los segmentos serializados de cada elemento.
- Text span: extraccion del fragmento exacto de texto del comando para acciones de escritura.
- Soporte bilingue declarado (ingles e indonesio) con plantillas en 50 locales no auditados.
- Inferencia local en ONNX Runtime y runtime Rust en FataDesk; dependencias Python, NumPy, ONNX Runtime y SentencePiece.
- Campo `key` siempre nulo: ninguna cabeza predice teclas todavia.

## Casos de uso

- Automatizacion de escritorio asistida: el modelo recibe un comando en lenguaje natural y el arbol de accesibilidad de la ventana activa y devuelve la accion a ejecutar sobre el elemento objetivo; es adecuado porque restringe la salida a elementos realmente observados, lo que reduce el riesgo de acciones sobre objetivos inexistentes.
- Clasificacion previa de riesgo en agentes locales: antes de ejecutar una accion, el nivel de riesgo y la decision (ejecutar, preguntar, abstenerse o confirmar) permiten activar guardas deterministas y solicitar confirmacion al usuario en operaciones peligrosas como borrar, enviar, pagar o instalar.
- Rellenado de formularios y campos de texto: la cabeza de text span extrae el fragmento exacto del comando del usuario para escribir en un campo, lo que garantiza que el texto tecleado sea una subcadena literal del comando y no una generacion libre.
- Investigacion en agentes de escritorio: sirve como linea base reproducible y ligera (16,7 M de parametros, 512 tokens de contexto) para estudiar politicas de decision y abstenccion en entornos de accesibilidad.
- Filtrado de comandos ambiguos: la clase `ask` de la cabeza de decision permite derivar al usuario los comandos que el modelo no puede resolver con seguridad, evitando ejecuciones erroneas.
- Integracion en pipelines de automatizacion de pruebas de interfaz: el modelo puede clasificar acciones sobre ventanas de prueba en CI (entorno donde el autor ha validado el modelo en Windows) para verificar que un comando produce la accion esperada.
- Prototipado de asistentes de accesibilidad: el uso de arboles AT-SPI y UI Automation permite construir asistentes que operen sobre la interfaz accesible en lugar de coordenadas de pantalla.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre plantillas sinteticas. Conjunto de test bloqueado v4 (25.000 ejemplos, primer y unico uso el 20 de diciembre de 2026):

| Cabeza | Precision |
|---|---|
| action | 1,0000 |
| decision | 0,9480 (clase mas debil: ask, 0,8054) |
| risk | 0,9850 |
| element pointer | 0,9951 |
| text span | 0,9996 |

Validacion v4: action 1,0000, decision 0,9508, risk 0,9866, pointer 0,9967, span 0,9992. Robustez del pointer: minusculas/mayusculas 0,9962, erratas 0,9423, etiquetas entrecomilladas 1,0000. Calibracion: ECE 0,0443; 29 errores con confianza mayor o igual a 0,99. El autor advierte de que la confianza no debe tratarse como probabilidad calibrada.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ONNX FP32 ocupa 67.576.038 bytes (aproximadamente 64,5 MiB) y el PyTorch 66.859.891 bytes (aproximadamente 63,8 MiB); con 16,7 M de parametros y contexto de 512 tokens, la huella de memoria es muy reducida y cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es mas que suficiente, y la inferencia en CPU con ONNX Runtime es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer; el modelo tambien esta pensado para ejecucion local en escritorio.
- Opciones de despliegue: ONNX Runtime (referencia `tools/infer_fata_action.py`), runtime Rust de FataDesk que carga ONNX Runtime dinamicamente, y checkpoint PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de clasificador.
- Latencia y throughput estimados: no disponibles; el script de referencia incluye `--benchmark N` para medir latencia de una observacion, pero no se publican cifras. La variante INT8 experimental tiene latencia y RAM sin medir.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Fata-Action es un clasificador de acciones de escritorio especifico de un dominio muy acotado (arbol de accesibilidad y comandos), no un modelo generativo de proposito general, por lo que las comparaciones habituales de tamano y contexto no son directamente aplicables. Datos comparativos: no disponible.

## Limitaciones y advertencias

- Version experimental (v0.1.0-experimental): el gate de publicacion no se ha superado y el autor recomienda no usar el modelo para controlar un escritorio real sin supervision.
- Metricas solo sobre datos sinteticos de plantilla: constituyen una cota superior; el rendimiento en aplicaciones reales, arboles de accesibilidad reales y escritorios graficos no esta demostrado (Linux validado solo headless bajo Xvfb; Windows validado en CI sobre una ventana de prueba).
- La cabeza de decision es el punto debil, especialmente la clase `ask` (0,8054); el modelo puede equivocarse con alta confianza (29 errores con confianza mayor o igual a 0,99; ECE 0,0443).
- La confianza es la probabilidad softmax de la cabeza mas debil y no esta calibrada; no debe interpretarse como probabilidad calibrada.
- Guardas obligatorias en cualquier despliegue: validar el objetivo contra la observacion, no leer ni escribir en campos de contrasena, texto tecleado como subcadena exacta del comando, texto en pantalla tratado como datos y no como instrucciones, confirmacion explicita del usuario para acciones peligrosas (borrar, enviar, pagar, instalar, cambios de seguridad) y parada de emergencia antes de la siguiente accion.
- No hay overlay grafico nativo todavia; la CLI de FataDesk usa un modelo mock por defecto y el modelo ONNX es opt-in.
- La variante INT8 experimental no se incluye porque falla con batch size mayor que 1 y su latencia y RAM no estan medidas.
- El campo `key` siempre es nulo: no hay prediccion de teclas.
- Idiomas: etiquetas en e y id; las plantillas cubren 50 locales sin auditoria nativa, por lo que la calidad por idioma no esta demostrada.
- Datos de entrenamiento no publicados y composicion no divulgada.
- El instalador de Windows no esta probado en el PC de un usuario real.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no obstante, las limitaciones tecnicas y de seguridad siguen aplicando en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/FataLabs/Fata-Action
- Repositorio FataDesk: https://github.com/FataLabs-Maker/FataDesk
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
