# el4s/adoptium

## Resumen

Adoptium es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario el4s y entrenado con la plataforma AutoScientist de Adaption Labs. Su proposito es muy concreto: dado un fragmento de codigo y un sintoma de fallo, localizar la unica linea o simbolo que constituye la causa raiz del defecto y devolver esa informacion como un objeto JSON compacto de seis campos que un agente de correccion pueda consumir.

El modelo no reescribe codigo ni propone parches completos; actua como un paso de triaje barato que se ejecuta en la ruta critica antes de invocar a un agente de arreglo mas costoso. Con 2.000 millones de parametros en el modelo base y un adaptador LoRA de rango 32, el repositorio ocupa aproximadamente 0,1 GB, lo que permite ejecutarlo en local o junto a un pipeline de integracion continua sin apenas coste de infraestructura.

Su relevancia actual reside en el patron de orquestacion multiagente: un modelo pequeno y especializado que siempre responde con el mismo esquema de seis campos (`approach`, `diagnosis`, `location`, `evidence`, `fix_hint`, `confidence`) simplifica el parseo y la automatizacion, y fue destilado a partir de demostraciones de Claude Opus 4.8 sobre 165 ejemplos escritos a mano en 16 lenguajes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA no declara numero de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-2B, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no declara idiomas naturales; el entrenamiento cubre 16 lenguajes de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT; requiere cargar el modelo base Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

Adoptium es un adaptador LoRA montado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El adaptador se entrena con `lora_r=32`, `lora_alpha=64`, `lora_dropout=0.05`, 4 epocas, tasa de aprendizaje 2e-4 y `train_on_inputs=false`. La model card indica que el entrenamiento se realizo en la plataforma AutoScientist de Adaption Labs y que convergio en la primera iteracion con una tasa de exito (win rate) de 0,9917 frente a un objetivo de 0,70.

Los datos de entrenamiento consisten en 165 ejemplos escritos a mano de la forma `(codigo + sintoma -> puntero JSON)`, cada uno con una unica causa raiz clara y una completacion dorada estricta de seis campos. Cubren 16 lenguajes (Python, JavaScript, TypeScript, Go, Rust, Java, C, C++, SQL, Bash, Ruby, PHP, C#, Kotlin, Swift y CSS) y clases de defecto como off-by-one, valores nulos, mutacion durante la iteracion, late binding de closures, `await` ausente, condiciones de carrera, comparacion de flotantes, desbordamiento de enteros, fugas de recursos, use-after-free, precedencia de operadores, aliasing por copia superficial y comparaciones `= NULL`. Cada objetivo fue redactado por Claude Opus 4.8 como demostracion de como localizar un defecto. Para alcanzar el minimo de filas de la plataforma, el conjunto se amplio a 1.155 filas variando solo la redaccion de la instruccion y la etiqueta del sintoma, reutilizando la completacion dorada byte a byte; la model card senala que una ejecucion anterior con aumento de datos generico se descarto por desviarse del contrato de salida.

## Capacidades

- Localizacion de errores en codigo: identifica la linea o simbolo concreto que causa un sintoma descrito por el usuario.
- Salida estructurada: devuelve siempre un objeto JSON minificado con las claves `approach`, `diagnosis`, `location`, `evidence`, `fix_hint` y `confidence`.
- Clasificacion de confianza: etiqueta cada localizacion como `high`, `medium` o `low`.
- Cobertura multilingue de lenguajes de programacion: 16 lenguajes, incluidos Python, JavaScript, TypeScript, Go, Rust, Java, C, C++, SQL, Bash, Ruby, PHP, C#, Kotlin, Swift y CSS.
- Integracion en flujos de agentes: el campo `fix_hint` esta disenado para pasarse a un agente de correccion, y el campo `location` para anotaciones de CI o revision humana.
- Generacion de texto conversacional: heredada del modelo base Qwen/Qwen3.5-2B, aunque el adaptador esta afinado para el contrato JSON.
- No soporta, segun la informacion disponible: vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Triaje previo en pipelines de CI/CD: ante un test que falla, se pasa el fragmento de codigo y el mensaje de error a Adoptium para obtener `location` y `fix_hint`, y se anota el resultado en el informe del build antes de invocar a un agente de correccion mas caro.
- Orquestacion multiagente de correccion automatica: un agente planificador llama a Adoptium como primer paso, recibe el puntero JSON y lo entrega a un agente de parcheo; el coste de 2B parametros hace viable ejecutar este paso en cada iteracion.
- Asistencia en revision de codigo: el modelo senala la causa raiz de un sintoma reportado en una pull request y aporta `evidence` con el fragmento exacto que demuestra el fallo, util para el revisor humano.
- Analisis de incidencias en produccion: dado un stack trace y el codigo relevante, Adoptium devuelve la linea sospechosa y una hipotesis de causa raiz que alimenta el sistema de tickets.
- Educacion y depuracion guiada: el campo `approach` explica en una linea el metodo de localizacion, lo que permite mostrar al estudiante como se razona el diagnostico sin reescribirle el programa.
- Clasificacion de defectos por clase: con 16 lenguajes y clases como off-by-one, condiciones de carrera o fugas de recursos, el modelo puede etiquetar incidencias para enrutarlas al equipo o especialista adecuado.
- Ejecucion local en estaciones de desarrollo: al ocupar 0,1 GB el adaptador y requerir solo el modelo base de 2B, puede ejecutarse en un portatil con GPU consumer para asistir en depuracion sin enviar codigo a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la tasa de exito del entrenamiento (win rate de 0,9917 frente a un objetivo de 0,70) en la plataforma AutoScientist, que no equivale a un benchmark estandar y no se acompana de comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en precision fp16 para el modelo base de 2B, mas el pequeno adaptador LoRA; en cuantizacion de 4 bits puede bajar a unos 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; NVIDIA RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque el modelo no necesita GPUs de centro de datos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8-16 GB) o RTX 4090 (24 GB), y en modelos con cuantizacion de 4 bits incluso en GPUs de 4 GB.
- Opciones de despliegue: la model card proporciona codigo con `transformers` y `peft` (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque el modelo base Qwen3.5-2B puede servirse con esas herramientas si se fusiona o carga el adaptador.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el modelo esta pensado para ejecutarse en la ruta critica por su tamano reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adoptium (el4s) | 2B base + LoRA | no disponible | Localizacion de bugs con salida JSON de seis campos | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B | 2B | no disponible | Modelo base generalista de texto | no disponible | Hugging Face |
| Modelos generalistas de codigo de 2B-7B | 2B-7B | variable | Generacion y correccion de codigo sin contrato JSON fijo | variable | Hugging Face |

La comparativa con alternativas especializadas en localizacion de bugs no esta disponible en la informacion proporcionada. Frente al modelo base Qwen/Qwen3.5-2B, Adoptium anade un contrato de salida estricto y un dominio acotado a la localizacion de defectos, a cambio de perder generalidad. Frente a modelos generalistas de codigo de mayor tamano, la ventaja es el coste de ejecucion y la previsibilidad del formato de salida.

## Limitaciones y advertencias

- Es un localizador, no un corrector: no reescribe el codigo ni garantiza que el parche derivado de `fix_hint` sea correcto.
- Disenado para una unica causa raiz por llamada; con defectos multiples o interactivos puede senalar solo uno o fallar.
- Afinado para fragmentos cortos con un sintoma explicitamente declarado; la precision puede degradarse con ficheros largos o sintomas vagos.
- Las etiquetas `confidence: low` o `medium` deben interpretarse como senal para verificar manualmente la localizacion.
- El conjunto de entrenamiento es muy pequeno (165 ejemplos originales ampliados a 1.155 filas por variacion de redaccion), lo que limita la cobertura de clases de defecto y lenguajes no representados.
- Riesgo de alucinacion en `location` y `evidence` cuando el fragmento de codigo no contiene realmente la causa del sintoma descrito.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-2B; no es un modelo autonomo y hereda las limitaciones y la licencia de dicho base, cuyo detalle no se especifica en la informacion disponible.
- La model card no declara idiomas naturales soportados ni longitud de contexto; no se debe asumir un rendimiento multilingue fuera del ingles tecnico de las instrucciones.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias ni soporte del autor; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- El prompt de sistema debe respetarse literalmente para que la salida mantenga el contrato JSON de seis campos.

## Enlaces

- Hugging Face: https://huggingface.co/el4s/adoptium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
