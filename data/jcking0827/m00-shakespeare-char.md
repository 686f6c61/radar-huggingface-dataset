# jcking0827/m00-shakespeare-char

## Resumen

m00-shakespeare-char es un modelo de lenguaje a nivel de caracter entrenado desde cero con nanoGPT sobre el corpus "tiny Shakespeare". Lo desarrolla el usuario jcking0827 como modelo de calentamiento dentro de un proyecto de aprendizaje para construir LLM pequenos de extremo a extremo sin coste. Es un GPT-2 de tipo decoder con 0,80 millones de parametros (812.416 en el checkpoint), 4 capas, 4 cabezas y dimension de embedding 128, con una longitud de contexto de solo 64 caracteres y un vocabulario de 65 caracteres.

El modelo resuelve un problema puramente didactico: demostrar el ciclo completo de entrenamiento de un transformer autoregresivo (tokenizacion por caracter, dataset, bucle de entrenamiento, evaluacion y muestreo) en una CPU de portatil en unos 37 minutos. Su relevancia no es de rendimiento sino de referencia: es un ejemplo minimo, reproducible y de coste cero que permite inspeccionar todas las piezas de un LLM sin infraestructura GPU.

No es un modelo utilizable en produccion. Genera texto con la forma superficial de una obra de Shakespeare (nombres de personaje en mayusculas, saltos de linea, palabras con apariencia arcaica), pero la mayoria de las palabras son inventadas y no hay coherencia semantica mas alla de unos pocos caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 style decoder (nanoGPT `model.py`) |
| Parametros totales | 0,80 M (812.416 en el checkpoint) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `ckpt.pt` (checkpoint nanoGPT en fp32, ~9,7 MB); vocabulario en `meta.pkl` y `vocab.json` |

Configuracion adicional: 4 capas, 4 cabezas de atencion, embedding de 128, dropout 0,0, sin bias, vocabulario de 65 caracteres.

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer estilo GPT-2 implementado en el `model.py` de nanoGPT: 4 bloques con atencion multi-cabeza causal y MLP, embedding de 128 dimensiones, sin bias y con dropout desactivado. El vocabulario es a nivel de caracter (65 simbolos), lo que elimina la necesidad de un tokenizador BPE y reduce el modelo a su expresion minima.

El entrenamiento usa el dataset tiny Shakespeare (1.115.394 caracteres de obras de dominio publico; 1.003.854 para entrenamiento y 111.540 para validacion, el ultimo 10 % del texto). Optimizador AdamW con learning rate 1e-3, 100 iteraciones de warmup, decaimiento coseno hasta 1e-4 en 2.000 iteraciones, weight decay 0,1, betas (0,9, 0,99) y recorte de gradiente de 1,0. El batch es de 12 secuencias de 64 caracteres. Se entreno solo en CPU (Intel Core Ultra 7), sin `torch.compile`, a unas 1,1 s por iteracion, durante aproximadamente 37 minutos. No se documenta RLHF, DPO ni ningun ajuste posterior.

Resultados de entrenamiento: mejor perdida de validacion de 1,8857 (por caracter, sobre el ultimo 10 % del texto) frente a 4,1649 en el paso 0, que corresponde aproximadamente a ln 65 (una prediccion aleatoria uniforme sobre el vocabulario). Al ser una perdida por caracter, no es comparable con modelos a nivel de token.

## Capacidades

- Generacion de texto autoregresiva a nivel de caracter, condicionada por un prefijo de hasta 64 caracteres.
- Reproduccion de la estructura superficial de un guion teatral: nombres de personaje en mayusculas, dos puntos, saltos de linea y palabras con morfologia pseudo-isabelina.
- Aprendizaje de palabras cortas frecuentes y de combinaciones de caracteres habituales en el corpus.
- Capacidad multilingue: no disponible; solo ingles.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y uso como agente: no soportado.
- Modo de razonamiento, vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Docencia de transformers desde cero: el modelo permite recorrer en una sola sesion de laboratorio el pipeline completo (codificacion por caracter, dataset, bucle de entrenamiento, evaluacion y muestreo) con un coste de computo de minutos en CPU.
- Validacion de infraestructura de entrenamiento: sirve como prueba de humo para verificar que un entorno de PyTorch, un script de entrenamiento o un pipeline de experimentos funcionan antes de escalar a modelos mayores.
- Estudio de la relacion entre perdida y calidad de muestreo: con un checkpoint de 812.416 parametros y una perdida de validacion conocida (1,8857) se puede analizar empiricamente hasta que punto una perdida por caracter baja se traduce en texto legible.
- Pruebas de reproducibilidad y determinismo: al ser un entrenamiento pequeno y documentado (configuracion completa en `config/train_m00_shakespeare_char.py`), es adecuado para comprobar que dos ejecuciones con la misma semilla y configuracion producen resultados equivalentes.
- Demostracion de inferencia en CPU: el script `sample.py` de nanoGPT con `--device=cpu --dtype=float32 --compile=False` permite mostrar generacion de texto sin GPU ni dependencias pesadas.
- Referencia de linea base en proyectos de investigacion educativa: cualquier modelo mayor entrenado sobre el mismo corpus puede compararse contra esta linea base de 0,80 M de parametros y 2.000 iteraciones.
- Integracion en tutoriales de Hugging Face Hub: el repositorio ilustra el flujo `hf download` de checkpoint y vocabulario y el uso de `torch.load(..., weights_only=True)` como buena practica de carga segura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de entrenamiento:

| Metrica | Valor |
|---|---|
| Parametros | 0,80 M (812.416) |
| Iteraciones de entrenamiento | 2.000 |
| Mejor perdida de validacion (por caracter) | 1,8857 |
| Perdida de validacion en el paso 0 | 4,1649 (aprox. ln 65) |
| Hardware | CPU de portatil (Intel Core Ultra 7), ~1,1 s por iteracion |
| Tiempo total de entrenamiento | ~37 minutos |

La perdida por caracter no es comparable con la perdida por token de modelos con tokenizador BPE, por lo que no se puede situar frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el checkpoint en fp32 ocupa unos 9,7 MB y el modelo se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. El autor documenta ejecucion en CPU con `--device=cpu --dtype=float32 --compile=False`.
- Cabe en cualquier GPU de consumo (y en CPU); no hay requisito minimo relevante.
- Opciones de despliegue: el flujo documentado es nanoGPT (`sample.py`) con PyTorch, NumPy y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `ckpt.pt` de nanoGPT no es directamente compatible con esos servidores.
- Latencia y throughput estimados: no disponibles para inferencia; el unico dato de velocidad es de entrenamiento (~1,1 s por iteracion en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel de tokenizacion | Licencia | Notas |
|---|---|---|---|---|---|
| m00-shakespeare-char | 0,80 M | 64 caracteres | Caracter | MIT | Entrenado en CPU en ~37 min; perdida de validacion 1,8857 |
| nanoGPT shakespeare_char (referencia) | ~10,6 M (configuracion por defecto) | 256 caracteres | Caracter | MIT | Configuracion de referencia del repositorio de Karpathy |
| GPT-2 small | 124 M | 1.024 tokens | BPE | MIT | Modelo preentrenado de proposito general, no comparable en tarea |
| char-rnn | no disponible | no disponible | Caracter | MIT | Referencia historica de generacion por caracter de Karpathy |

Los datos de nanoGPT shakespeare_char, GPT-2 small y char-rnn provienen de conocimiento general del ecosistema y no de la informacion proporcionada en esta ficha; se incluyen solo como orientacion de categoria. No hay benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- Es un modelo de juguete: aprende la forma de una obra de teatro y palabras cortas frecuentes, no significado. La mayoria de las palabras generadas son inventadas.
- El contexto es de solo 64 caracteres, por lo que no puede mantener una idea ni una coherencia mas alla de unas pocas palabras.
- No tiene ajuste por instrucciones ni ajuste de seguridad; no responde a prompts en el sentido conversacional.
- Solo ingles y solo el dominio de Shakespeare; cualquier otro texto produce salidas degeneradas.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo genera palabras inexistentes de forma sistematica, lo que lo hace inutil para cualquier tarea que requiera exactitud factual.
- Restricciones de licencia: MIT, uso comercial permitido sin condiciones relevantes. El texto de Shakespeare es de dominio publico y nanoGPT tambien es MIT.
- Caveat de produccion: `meta.pkl` es un pickle de Python; el autor recomienda construir el codificador desde `vocab.json` si no se quiere cargar un pickle descargado de internet, y cargar los `.pt` con `torch.load(..., weights_only=True)`.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB; no hay evidencia de uso ni mantenimiento por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jcking0827/m00-shakespeare-char
- nanoGPT (codigo base): https://github.com/karpathy/nanoGPT
- char-rnn (origen del dataset tiny Shakespeare): https://github.com/karpathy/char-rnn
