# MAIN-Lab/deepseek-coder-1.3b-animate

## Resumen

`MAIN-Lab/deepseek-coder-1.3b-animate` es un adaptador LoRA publicado por MAIN Lab sobre el modelo base `deepseek-ai/deepseek-coder-1.3b-instruct`, orientado a una tarea muy concreta: convertir una frase en ingles en una animacion SVG autocontenida (SVG + CSS, sin JavaScript). El adaptador se distribuye como pesos PEFT en formato safetensors y ocupa aproximadamente 0,1 GB en el repositorio.

El modelo resuelve el problema de generar animaciones vectoriales completas a partir de una descripcion breve en lenguaje natural, una tarea en la que el modelo base de 1.3B parametros falla de forma casi sistematica (0 aciertos de 50 en la evaluacion del autor). Tras el ajuste fino con LoRA, el adaptador alcanza 37 aciertos de 50 en pruebas con enunciados nuevos, acercandose al profesor usado para generar los datos (Claude Code, 49 de 50).

Es relevante como ejemplo de destilacion de conocimiento desde un modelo grande hacia un modelo pequeno mediante datos sinteticos y LoRA, entrenado en GPUs gratuitas de Kaggle (2x T4). No es un modelo de proposito general: su utilidad esta acotada a un vocabulario cerrado de 24 objetos, 8 colores, 11 movimientos y 8 fondos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de DeepSeek-Coder 1.3B Instruct) con adaptador LoRA |
| Parametros totales | 1.3B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (rank 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el adaptador es compatible con cuantizacion del modelo base via PEFT) |
| Idiomas soportados | ingles (la model card indica explicitamente "English briefs only") |
| Licencia | DeepSeek License Agreement (`other`, con restricciones de uso) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-Coder 1.3B Instruct, un transformer decoder-only de 1.3B parametros especializado en codigo. El ajuste se realizo con LoRA de rango 32 en todas las capas lineales, durante 3 epocas, con tasa de aprendizaje 2e-4 y calculo de la perdida unicamente sobre los tokens del SVG generado. El entrenamiento se ejecuto en 2x T4 (Kaggle).

Los datos de entrenamiento consisten en 2.980 escenas sinteticas generadas por Claude Code, que diseno los objetos, colores y movimientos y los combino en escenas de entrenamiento. El objetivo es ensenar al modelo a componer animaciones SVG+CSS a partir de frases en ingles, sin que invente elementos fuera del repertorio aprendido. La evaluacion se realizo con 50 enunciados en redaccion libre, verificados por un script que analiza posiciones reales y pixeles a lo largo del tiempo, mas un juez ciego (Gemma 4 12B).

## Capacidades

- Generacion de animaciones SVG con CSS embebido (sin JavaScript) a partir de una frase en ingles.
- Composicion de escenas con hasta tres objetos simultaneos, con color, movimiento y fondo.
- Repertorio cerrado de 24 objetos (cohete, coche, autobus, tren, velero, pez, medusa, pajaro, mariposa, globo, pelota, nube, estrella, corazon, planeta, ovni, fantasma, robot, flor, paraguas, cometa, engranaje, seta, piruleta).
- 8 colores, 11 movimientos y 8 fondos (dia, noche, atardecer, bajo el agua, espacio, desierto, nieve, ciudad).
- Generacion de codigo en el sentido de emitir documentos SVG validos.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma documentada.
- Capacidad multilingue limitada al ingles en los enunciados de entrada.

## Casos de uso

- Generacion de ilustraciones animadas para paginas web: el modelo produce un SVG+CSS listo para incrustar en HTML a partir de una frase, util para prototipos, banners o secciones hero sin dependencias de JavaScript.
- Creacion de material didactico interactivo: docentes pueden describir una escena (por ejemplo, "un pez nada bajo el agua con una medusa") y obtener una animacion vectorial ligera para presentaciones o ejercicios.
- Prototipado rapido de interfaz: disenadores pueden generar placeholders animados en segundos para validar composiciones antes de encargar arte final.
- Generacion de sprites vectoriales para videojuegos sencillos o demos: objetos animados como engranajes, estrellas o robots pueden exportarse y reutilizarse como assets SVG.
- Automatizacion de contenido para redes o newsletters: a partir de una lista de frases, un pipeline puede generar multiples animaciones para piezas graficas.
- Investigacion en destilacion de modelos: el adaptador sirve como caso de estudio reproducible de ajuste LoRA de un modelo de 1.3B con datos sinteticos generados por un modelo mayor, entrenado en hardware de consumo.
- Evaluacion de generacion de codigo estructurado: el SVG+CSS resultante es verificable de forma automatica (parseo XML, analisis de pixeles), lo que lo convierte en un banco de pruebas para metricas de fidelidad.

## Benchmarks y rendimiento

Datos de la evaluacion del autor sobre 50 enunciados en redaccion libre (una escena se considera correcta solo si todos los objetos, colores, movimientos y el fondo son correctos):

| Modelo | Todo correcto | Colores | Movimiento | Fondo |
|---|---|---|---|---|
| DeepSeek-Coder 1.3B antes (+ 2 ejemplos) | 0/50 | 3/50 | 2/50 | 12/50 |
| DeepSeek-Coder 6.7B sin entrenar (+ 2 ejemplos) | 1/50 | 14/50 | 15/50 | 23/50 |
| Este adaptador | 37/50 | 43/50 | 40/50 | 50/50 |
| Claude Code (profesor) | 49/50 | 50/50 | 50/50 | 50/50 |

Desglose por numero de objetos: 1 objeto, 10 de 10; 2 objetos, 20 de 27; 3 objetos, 7 de 13. La verificacion combino un script de analisis de posiciones y pixeles en el tiempo con un juez ciego (Gemma 4 12B).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un modelo base de 1.3B en FP16 se situa en torno a 3 GB, y en cuantizacion de 4 bits alrededor de 1-1,5 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en 2x T4, lo que indica que el ajuste cabe en GPUs de gama media; para inferencia basta una GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) usando cuantizacion.
- Opciones de despliegue: el ejemplo oficial usa `torch`, `transformers`, `peft` y `huggingface_hub`; al ser un adaptador PEFT, puede cargarse con el modelo base en vLLM, TGI o llama.cpp tras fusionar el adaptador y convertir a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-Coder 1.3B Instruct (base) | 1.3B | no disponible | 0/50 escenas correctas | DeepSeek License | Hugging Face |
| DeepSeek-Coder 6.7B Instruct (sin entrenar) | 6.7B | no disponible | 1/50 escenas correctas | DeepSeek License | Hugging Face |
| Este adaptador (LoRA sobre 1.3B) | 1.3B + LoRA | no disponible | 37/50 escenas correctas | DeepSeek License | Hugging Face |
| Claude Code (profesor, modelo cerrado) | no disponible | no disponible | 49/50 escenas correctas | propietaria | servicio comercial |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos frente a otros generadores de SVG o modelos de codigo de tamano similar.

## Limitaciones y advertencias

- El modelo compone dibujos aprendidos; no inventa objetos ni movimientos nuevos. Todo lo que quede fuera de los 24 objetos, 8 colores, 11 movimientos y 8 fondos es territorio no probado.
- Con tres objetos falla casi la mitad de las veces, normalmente por omitir uno.
- Solo acepta enunciados en ingles.
- La licencia DeepSeek incluye restricciones de uso que se aplican tambien al adaptador; es necesario revisar el acuerdo antes de un uso comercial.
- Riesgo de alucinacion en el sentido de generar SVG mal formados o con propiedades CSS no soportadas por navegadores; conviene validar la salida con un parser XML y pruebas de renderizado.
- No hay datos publicados sobre sesgos, contexto maximo ni comportamiento fuera del dominio de animaciones SVG.
- El modelo depende del modelo base: hay que descargar `deepseek-ai/deepseek-coder-1.3b-instruct` ademas del adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MAIN-Lab/deepseek-coder-1.3b-animate
- Ejemplos de salida: https://huggingface.co/MAIN-Lab/deepseek-coder-1.3b-animate/tree/main/examples
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
- Sitio del autor: https://main-lab.pages.dev
