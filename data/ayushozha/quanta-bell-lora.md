# ayushozha/quanta-bell-lora

## Resumen

Quanta Bell LoRA (identificador `ayushozha/quanta-bell-lora`) es un adaptador PEFT de tipo LoRA desarrollado por el usuario ayushozha sobre el modelo base Qwen3-0.6B. Su proposito es muy especifico y acotado: inferir un ajuste experimental registrado a partir de cuatro recuentos conjuntos etiquetados en la configuracion de Alice cero, dentro de un contexto de fisica cuantica y desigualdades de Bell. Fue preparado para la competicion White Circle Halo Competition (categoria ft-hf) y no esta disenado para razonamiento cuantico general, prediccion de eventos individuales ni control de equipamiento fisico.

El adaptador se entrena con supervisicion (SFT) mediante la herramienta Halo 1.3.0 sobre 1.536 ejemplos derivados de 106.496 eventos observados del archivo experimental de Storz et al. (ETH). El checkpoint final corresponde a tres epocas y 288 pasos, con rango 32, alpha 64, tasa de aprendizaje 0,0001, schedule coseno y semilla 107. Cada grupo de datos aparece en uno de 16 layouts distintos y no se emplearon observaciones simuladas ni objetivos generados.

La relevancia de este modelo es acotada pero ilustrativa: demuestra como un modelo de lenguaje pequeno (0,6 mil millones de parametros) puede adaptarse mediante LoRA a una tarea de clasificacion binaria sobre datos cientificos reales, superando de forma notable a su base en la tarea concreta (3.991 aciertos frente a 2.303 sobre 4.608 presentaciones). No obstante, su alcance es experimental y su utilidad practica fuera de ese dominio es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (modelo base); adaptador LoRA con rango 32 y alpha 64 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre Qwen3-0.6B, un transformer decoder de 0,6 mil millones de parametros. El entrenamiento se realizo con Halo 1.3.0 en modo de ajuste fino supervisado, con tasa de aprendizaje 0,0001, schedule coseno, batch de 4 con cuatro pasos de acumulacion y semilla 107, durante tres epocas y 288 pasos totales. El checkpoint final es el resultante de ese proceso.

Los datos de entrenamiento proceden integramente de mediciones reales: 1.536 ejemplos derivados de 106.496 eventos observados del archivo de Storz et al. (ETH), con cada grupo presentado en uno de 16 layouts. No se introdujeron observaciones simuladas ni objetivos generados. La tarea consiste en inferir un ajuste registrado a partir de cuatro recuentos conjuntos etiquetados en la configuracion de Alice cero, aportando ademas los resultados de medicion de ambas partes y una regla cualitativa de signo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria especializada: infiere un ajuste experimental a partir de cuatro recuentos conjuntos etiquetados.
- Evaluacion mediante comparacion de logits del siguiente token (0 frente a 1) con padding izquierdo, usando el comando `quanta/experiment.py eval` del checkout de Halo.
- Procesamiento de presentaciones con 256 eventos por tabla y 24 layouts por grupo.
- Aplicacion de una regla cualitativa de signo suministrada en la entrada.
- Generacion de texto libre: tecnicamente posible por herencia del modelo base, pero el autor advierte que es una prueba distinta y no es el objetivo del adaptador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma especifica.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos docentes sobre desigualdades de Bell: el adaptador permite clasificar recuentos conjuntos y comparar el resultado con el ajuste registrado, sirviendo como material didactico en cursos de fisica cuantica.
- Validacion de pipelines de analisis de datos experimentales: se puede integrar en el flujo de evaluacion de Halo para contrastar automaticamente presentaciones de 256 eventos frente a los ajustes esperados.
- Investigacion sobre adaptacion de LLM a dominios cientificos: sirve como caso de estudio de como un LoRA de rango 32 sobre un modelo de 0,6B mejora sustancialmente en una tarea de clasificacion acotada (3.991 frente a 2.303 aciertos).
- Auditoria de reglas cualitativas: el modelo aplica una regla de signo suministrada y permite verificar que se cumple en todos los grupos evaluados.
- Experimentos de evaluacion de robustez: con 16 layouts distintos por grupo, se puede estudiar el comportamiento del adaptador ante variaciones de presentacion de los datos.
- Docencia en competiciones de machine learning: como referencia de submission en la White Circle Halo Competition (categoria ft-hf) para equipos que abordan tareas de clasificacion cientifica con modelos pequenos.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador | Notas |
|---|---|---|---|
| Aciertos sobre 4.608 presentaciones (256 eventos/tabla) | 2.303 | 3.991 | Comparacion de logits del siguiente token |
| Grupos con los 24 layouts correctos (sobre 192) | 95 | 90 | Requiere acierto en todos los layouts del grupo |
| Regla de signo | no disponible | pasa todos los grupos | Evaluacion cualitativa |

El tamano de muestra se eligio retrospectivamente para separar los recuentos. Los resultados reflejan un unico archivo de adquisicion y una unica semilla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,6B en precision completa requiere del orden de 1,2-2,5 GB, y el adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por el reducido tamano del modelo base; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, con holgura, incluso en GPUs de gama baja.
- Opciones de despliegue: el autor indica el uso del checkout de Halo (`quanta/experiment.py eval`) con rutas al adaptador y al dataset; requiere cargar por separado los pesos del modelo base. El despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quanta Bell LoRA (este) | 0,6B + LoRA r32 | no disponible | Clasificacion de ajustes de Bell | apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |
| Adaptadores LoRA cientificos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores comparables en la misma tarea especifica de inferencia de ajustes de Bell. La comparativa mas directa es con el propio modelo base, sobre el que el adaptador mejora en la tarea concreta pero del que hereda todas sus limitaciones generales.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no esta disenado para razonamiento cuantico general, prediccion de eventos individuales ni control de equipamiento fisico.
- Resultados basados en un unico archivo de adquisicion (ETH) y una unica semilla de entrenamiento, lo que limita la generalizacion de las cifras reportadas.
- El tamano de muestra se eligio retrospectivamente para separar los recuentos, lo que puede introducir sesgo en la evaluacion.
- El directorio `blind/` conserva salidas originales y metadatos de grupo del estudio historico completo; algunos presupuestos menores tenian prompts repetidos entre splits.
- La evaluacion se realiza comparando logits del siguiente token, no mediante generacion libre; los resultados de generacion libre pueden diferir.
- Riesgo de alucinacion inherente al modelo base, aunque la tarea acotada de clasificacion binaria lo mitiga parcialmente.
- Idioma limitado al ingles.
- Licencia apache-2.0 para el adaptador, que sigue la licencia del modelo base; los datos incorporan transformaciones de mediciones ETH bajo CC BY 4.0, por lo que su reutilizacion debe respetar esa atribucion.
- Solo 1 like y 0 descargas en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ayushozha/quanta-bell-lora
- Modelo base Qwen3-0.6B (revision de entrenamiento): https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Archivo experimental de Storz et al. (ETH): https://doi.org/10.3929/ethz-b-000624026
- Licencia CC BY 4.0 de los datos: https://creativecommons.org/licenses/by/4.0/
