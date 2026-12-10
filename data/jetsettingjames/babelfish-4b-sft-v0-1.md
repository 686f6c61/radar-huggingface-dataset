# JetsettingJames/Babelfish-4B-SFT-v0.1

## Resumen

Babelfish-4B-SFT-v0.1 es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por JetsettingJames. Su proposito es traducir ideas cientificas a lenguaje visual: recibe la descripcion de una idea de video divulgativo (plan de la imagen, plan del video completo, hechos con sus fuentes y las frases con sus marcas de tiempo) y genera un programa de imagen en el lenguaje de lineas de Penmark, que un motor en navegador compila y dibuja. No es un modelo de proposito general, sino un componente especializado dentro de un pipeline de generacion de video explicativo.

El checkpoint es experimental y el propio autor advierte que no esta validado para uso en produccion. Se entreno con 98 demostraciones generadas por un profesor (DeepSeek V4.1 Flash) a partir de 26 articulos de arXiv, con LoRA de rango 32, tres epocas y una longitud maxima de 12.288 tokens. La relevancia actual reside en que es una prueba controlada de que los datos de profesor real superan a los datos de plantilla en una tarea de generacion de codigo visual estructurado, algo que los experimentos previos con plantillas no lograban.

El modelo no es un chat generalista ni un asistente conversacional: su unica funcion es producir programas Penmark correctos y con pasos temporizados sincronizados con la narracion. Su tamano efectivo es el del adaptador (0,3 GB en el repositorio), que se aplica sobre el modelo base de 4B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA/PEFT de rango 32 |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 32 (tamano del repo 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones del adaptador) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) con LoRA de rango 32 sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parametros. La tasa de aprendizaje fue de 3,375e-4 con decaimiento lineal, 3 epocas, batch de 8, semilla 0 y 36 pasos totales, con el modo de pensamiento desactivado mediante el renderer `qwen3_5_disable_thinking`. El entrenamiento consumio 1.333.861 tokens y se ejecuto en 5 minutos 38 segundos en el servicio Tinker. El checkpoint se identifica como `qwen3.5-4b__teacher-98__ep3__r32-lr3.375e-4-b8-s0`.

El dataset consta de 98 filas de entrenamiento y 26 de desarrollo extraidas de 26 articulos de arXiv con licencia CC BY 4.0, dos articulos por cada uno de 13 campos cientificos, con particion por articulo (20 de entrenamiento, 6 de desarrollo). El profesor DeepSeek V4.1 Flash genero el guion, los hechos con su ubicacion en el articulo, el plan y el programa de imagen de cada fila. Cada fila supero compuertas estrictas: cero errores de compilacion, cero fallos de comprobacion, piso de contenido, cero fallos semanticos graves, un paso temporizado en cada frase y una cita de fuente en cada objeto que muestra un numero con fuente. La curva de perdida muestra validacion estancada tras la epoca 2 (0,340) mientras el benchmark siguio mejorando hasta la epoca 3, lo que indica que la perdida de validacion por si sola habria detenido el entrenamiento demasiado pronto.

## Capacidades

- Generacion de programas de imagen en el lenguaje de lineas de Penmark (`obj` para declarar objetos, `@` para temporizar pasos con la narracion).
- Sincronizacion de pasos visuales con marcas de tiempo de las frases de la narracion.
- Citas de fuente: 26 de 27 respuestas en el conjunto de prueba citan una fuente.
- Uso de valores realistas (decimales, incertidumbres, exponentes, unidades) en 92 de 98 filas de entrenamiento.
- Tipos de visualizacion: diagrama (46 usos), icono (46), numberline (45) y barras (43) como los mas frecuentes.
- Funciona sin documentacion del lenguaje en el prompt, que es el modo para el que fue entrenado.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de visuales para video divulgativo cientifico: dado el plan de una idea y las frases con marcas de tiempo, el modelo produce el programa Penmark que el motor compila en el navegador, listo para incrustar en la linea de tiempo del video.
- Prototipado rapido de graficos explicativos: un investigador puede convertir un concepto de un articulo en un diagrama, numberline o grafico de barras temporizado sin escribir el programa a mano.
- Sincronizacion de animaciones con narracion: el modelo inserta lineas `@` que alinean cada paso visual con la frase correspondiente, util para pipelines de sintesis de voz y video.
- Evaluacion de calidad de datos de profesor frente a plantillas: sirve como referencia reproducible para equipos que investigan si el SFT con demostraciones reales supera al entrenamiento con datos sinteticos de plantilla.
- Generacion de material educativo con citas: al citar la fuente en los objetos con numeros, encaja en flujos que requieren trazabilidad de datos cientificos.
- Base para ajuste adicional en dominios concretos: el adaptador LoRA de rango 32 puede reentrenarse o combinarse con otros adaptadores sobre Qwen3.5-4B para especializar el estilo visual.

## Benchmarks y rendimiento

Resultados medidos sobre 27 tareas congeladas de validacion de cuatro articulos, un intento por tarea y cadena de reparacion desactivada. "Limpio" significa que compila y supera todas las comprobaciones estructurales.

| Modelo | Documentacion en prompt | Compila | Limpio |
|---|---|---|---|
| Babelfish-4B-SFT-v0.1 | ninguna | 11 | 8 |
| Babelfish-4B-SFT-v0.1 | completa | 8 | 6 |
| Experimento de plantilla, 100 filas | ninguna | 0 | 0 |
| Experimento de plantilla, 500 filas | ninguna | 0 | 0 |
| Experimento de plantilla, 500 filas | completa | 11 | 9 |
| Modelo base sin entrenar | completa | 8 | 0 |
| Produccion (DeepSeek V4.1 Flash) | completa | 13 | 2 |

Frente a cualquiera de los experimentos de plantilla sin documentacion: 8 tareas ganadas y ninguna perdida (prueba de signos exacta, p = 0,008). Frente al modelo de produccion: 8 contra 2 limpias, p = 0,11, no significativo con 27 tareas; con su etapa de pacing, produccion alcanza 9. En 20 filas de desarrollo de 6 articulos no vistos, el modelo queda limpio en 8.

Comportamiento sin documentacion:

| Medida | v0.1 | Experimento de plantilla, 500 filas |
|---|---|---|
| Respuestas sin paso temporizado | 0 de 27 | 14 de 27 |
| Respuestas que citan fuente | 26 de 27 | 0 de 27 |
| Respuestas que agotan el limite de tokens | 1 | 12 |

Calidad educativa segun dos jueces ciegos (no personas), sobre hojas de contacto de programas compilados, cinco items de 0 a 2:

| Modelo | Documentacion | Imagenes compiladas (0 a 10) | Las 27 tareas, fallos como 0 |
|---|---|---|---|
| Produccion | completa | 7,1 | 3,4 |
| v0.1 | completa | 6,9 | 2,1 |
| v0.1 | ninguna | 6,2 | 2,5 |
| Modelo base sin entrenar | completa | 5,0 | 1,7 |
| Experimento de plantilla, 500 filas | completa | 3,3 | 1,3 |

## Requisitos de hardware

- VRAM estimada: no documentada por el autor. Como referencia, un modelo denso de 4B en FP16 requiere aproximadamente 8 GB de VRAM para inferencia; en cuantizacion de 4 bits, alrededor de 3-4 GB, aunque el adaptador no publica cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 o una A100/H100 son suficientes; una GPU consumer de 8-12 GB deberia bastar en FP16.
- Cabe en GPU consumer: si, por el tamano del modelo base de 4B, aunque el autor no lo confirma.
- Opciones de despliegue: el adaptador se carga con la libreria `peft` sobre Qwen3.5-4B; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (5 min 38 s) y senala que el modelo es mas lento y mas caro por programa que el modelo de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas limpias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Babelfish-4B-SFT-v0.1 | 4B (base) + LoRA r32 | 12.288 tokens | 8 de 27 | apache-2.0 | Hugging Face |
| Modelo base Qwen3.5-4B sin entrenar | 4B | no disponible | 0 de 27 | apache-2.0 | Hugging Face |
| Produccion (DeepSeek V4.1 Flash) | no disponible | no disponible | 2 de 27 (9 con pacing) | propietaria | servicio |
| Experimento de plantilla, 500 filas | 4B (base) | no disponible | 9 de 27 (11 compiladas) | no disponible | no publico |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de otros adaptadores Penmark comparables.

## Limitaciones y advertencias

- Checkpoint experimental: el autor indica explicitamente que no esta validado para uso.
- No supera al modelo de produccion: compila menos programas y es mas lento y caro por programa.
- Sesgo de datos: los resaltados dominan los pasos (57% del total), las ecuaciones son casi inexistentes (1 fila de 98) y la compuerta semantica deja pasar algunos valores inventados, que los jueces detectaron.
- Riesgo de alucinacion de valores numericos y de fuentes, pese a que la mayoria de respuestas citan fuente.
- Idioma limitado al ingles; no se documenta soporte de castellano.
- Contexto maximo de 12.288 tokens; entradas mas largas no estan soportadas.
- Uso comercial: la licencia apache-2.0 del adaptador lo permite, pero el autor no aclara las condiciones del proveedor del profesor (DeepSeek V4.1 Flash) para reutilizar sus salidas, aunque afirma haberlas leido en origen.
- Dependencia del ecosistema Penmark: el modelo solo es util dentro de ese pipeline de compilacion y dibujo.
- Solo 27 tareas de evaluacion; las diferencias frente a produccion no son estadisticamente significativas (p = 0,11).
- El modelo funciona mejor sin documentacion en el prompt, lo que limita su uso como generador general de codigo Penmark documentado.

## Enlaces

- Hugging Face: https://huggingface.co/JetsettingJames/Babelfish-4B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
