# dakshpanchal22/arrax-5.1

## Resumen
Arrax 5.1 es un modelo de lenguaje a nivel de caracter entrenado desde cero por dakshpanchal22, desarrollador individual, como primera entrega de su serie AI Lab. Se trata de un transformer causal de 4 bloques con 6 cabezas de atencion y dimension de modelo 192, con 1.838.400 parametros y una ventana de contexto de 256 caracteres. Su vocabulario es de 65 caracteres y esta entrenado unicamente sobre el corpus tiny Shakespeare.

El modelo no resuelve un problema de produccion: es un ejercicio educativo reproducible, con codigo legible linea por linea y entrenamiento completo en una sola vCPU (Xeon Platinum 8375C) durante 30 minutos y 55 segundos. Aun asi, resulta relevante como referencia didactica para entender el pipeline completo de un transformer desde la atencion por cabezas hasta la perdida en bits por caracter (2,67 frente a 4,174 de una prediccion uniforme).

Las limitaciones son explicitas en la propia model card: el modelo ha aprendido la forma del texto (etiquetas de personaje, saltos de linea, puntuacion) pero no el vocabulario; la mayoria de las palabras que genera son inventadas. No sigue instrucciones y la curva de perdida seguia descendiendo cuando termino el computo disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de caracter, 4 bloques, 6 cabezas, d_model 192, pre-LayerNorm con conexiones residuales y MLP GELU |
| Parametros totales | 1.838.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible; pesos en PyTorch float, sin versiones cuantizadas publicadas |
| Idiomas soportados | en (ingles; de hecho, solo estilo shakesperiano) |
| Licencia | MIT |
| Formato de pesos | archivo PyTorch (`.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento
Transformer decoder-only a nivel de caracter implementado a mano: proyecciones q/k/v, separacion en cabezas, scoring `q @ kᵀ / sqrt(d_head)`, mascara triangular, softmax, ponderacion de valores, concatenacion y proyeccion final. No usa `nn.MultiheadAttention` ni `nn.TransformerEncoder`. Incluye pre-LayerNorm con conexiones residuales, MLP con GELU y cabeza de salida con weight tying respecto al embedding de tokens.

Entrenamiento: AdamW con 150 pasos de warmup y decaimiento coseno hasta el 10 % del pico, dropout 0,1 y clipping de gradiente en 1,0. Datos: tiny Shakespeare con 1.003.854 caracteres de entrenamiento y 111.540 de validacion. 1.600 pasos, 6.553.600 tokens vistos (6,52 epocas), 3.533 tokens/s en una vCPU. Perdida final de entrenamiento 1,6785 y de validacion 1,8519 (2,67 bits por caracter, frente a 4,174 de la prediccion uniforme sobre 65 simbolos). La perdida de validacion descendia aun unos 0,015 cada 100 pasos al agotarse el computo. No hay RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generacion de texto por continuacion de prefijo, con control de temperatura (el autor documenta muestras a 0,5, 0,8 y 1,2).
- Nivel de caracter: reproduce formato de guion teatral, etiquetas de personaje, lineas en blanco y saltos de verso.
- Generacion determinista mediante semilla del generador de PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles y restringido al dominio de tiny Shakespeare.
- No tiene modo de pensamiento, vision, audio ni capacidades multimodales.
- No sigue instrucciones: continua texto, no responde preguntas.

## Casos de uso
- Docencia de transformers desde cero: el codigo (atencion manual, weight tying, esquema AdamW con warmup y coseno) es lo bastante corto para leerse linea por linea en una asignatura o taller de introduccion.
- Reproduccion de experimentos en CPU: el entrenamiento completo cabe en 31 minutos en una vCPU con 1,9 GB de RAM, ideal para practicas sin GPU.
- Demostracion de perdida en bits por caracter: permite comparar 2,67 bpc frente a los 4,174 de la prediccion uniforme como ejemplo de metrica de compresion.
- Estudio de calibracion de temperatura: el autor publica muestras a 0,5, 0,8 y 1,2, lo que sirve para ilustrar el efecto de la temperatura sobre coherencia y repeticiones.
- Ejemplo de model card honesta: el documento corrige explicitamente un recuento de parametros erroneo (1.825.920 frente a 1.838.400) y documenta que la curva no estaba convergida, como caso practico de documentacion tecnica.
- Prueba de infraestructura de descarga e inferencia: util para validar un flujo `hf_hub_download` y carga de checkpoints PyTorch con configuracion embebida.
- Demo en navegador: el modelo se ejecuta en la web del autor y como Space, lo que sirve como ejemplo minimo de despliegue cliente-side de un modelo diminuto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Parametros | 1.838.400 |
| Capas / cabezas / d_model / contexto | 4 / 6 / 192 / 256 |
| Datos | tiny Shakespeare, 1.003.854 caracteres de train, 111.540 de val |
| Pasos | 1.600 |
| Tokens vistos | 6.553.600 (6,52 epocas) |
| Hardware | 1 vCPU (Xeon Platinum 8375C), 1,9 GB RAM, sin GPU |
| Tiempo total | 1.855 s (30 min 55 s) |
| Throughput | 3.533 tokens/s |
| Perdida final de train | 1,6785 |
| Perdida final de validacion | 1,8519 |
| Bits por caracter | 2,67 (prediccion uniforme: 4,174) |
| Perdida de validacion por paso | 200 → 2,4737; 400 → 2,3968; 600 → 2,2054; 800 → 2,0605; 1000 → 1,9819; 1200 → 1,9129; 1400 → 1,8743; 1600 → 1,8519 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos de la misma categoria.

## Requisitos de hardware
- Inferencia en CPU: el autor ejecuta el modelo en una vCPU con 1,9 GB de RAM; por el tamano (1,84 M de parametros), la huella de memoria de pesos en float32 ronda los 7 MB.
- GPU recomendadas: no son necesarias; cualquier GPU consumer (por ejemplo RTX 4090, RTX 3060 o inferiores) puede ejecutarlo, aunque el modelo es demasiado pequeno para aprovecharla.
- Cabe ampliamente en GPU consumer y en dispositivos de borde; tambien se ejecuta en el navegador segun la demo publicada.
- Opciones de despliegue: el codigo de inferencia es PyTorch puro (`fordward`/`generate` sobre el checkpoint `.pt`). No hay conversiones publicadas a GGUF, ni soporte documentado de vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: en el entrenamiento en una vCPU se midio 3.533 tokens/s; no se han publicado cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arrax 5.1 | 1.838.400 | 256 caracteres | tiny Shakespeare a nivel de caracter | MIT | Hugging Face, demo web y Space |
| nanoGPT (Karpathy) | Configurable (referencia: 10,65 M en shakespeare_char) | 256 tokens a nivel de caracter | tiny Shakespeare | MIT | Repositorio publico, sin pesos preentrenados oficiales |
| Otros transformers a nivel de caracter entrenados sobre tiny Shakespeare | no disponible | no disponible | tiny Shakespeare | variable | no disponible |

La comparativa con benchmarks no esta disponible porque el autor no publica metricas frente a alternativas. Frente a nanoGPT, la diferencia principal es que Arrax 5.1 publica pesos, perdida final y una demo en navegador, con un recuento de parametros menor (1,84 M frente a los 10,65 M de la configuracion `shakespeare_char` de nanoGPT, que a su vez no tiene checkpoint oficial distribuido).

## Limitaciones y advertencias
- Ha aprendido la forma, no el vocabulario: la mayoria de las palabras de contenido son inventadas; los nombres reales (ROMEO, LEONTES, CAPULET) aparecen donde corresponde un nombre.
- No convergido: 6,5 epocas sobre un corpus de 1 MB es un entrenamiento limitado por computo; la perdida de validacion seguia bajando cuando termino.
- Solo ingles y solo Shakespeare: no sabe nada fuera de ese corpus.
- Sin seguimiento de instrucciones: solo continua texto, no responde preguntas.
- Riesgo alto de alucinacion por diseno: el modelo produce palabras inexistentes de forma sistematica.
- Sensibilidad a la temperatura: a 0,5 el texto es seguro y repetitivo; a 1,2 inventa tanto hablantes como palabras.
- Licencia MIT: permite uso comercial, pero el modelo no tiene ningun valor funcional en produccion.
- No hay cuantizaciones publicadas, ni versiones safetensors o GGUF, ni pipeline declarado en Hugging Face; el uso requiere cargar el codigo del repositorio `ai-lab` y el checkpoint `.pt` (`weights_only=False`).
- El autor corrige en la model card un recuento anterior erroneo de parametros (1.825.920, 12.480 de menos por no contar correctamente la cabeza de salida con weight tying); si se citan cifras de terceros conviene comprobar cual figura usan.
- El modelo cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso ni de validacion por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/dakshpanchal22/arrax-5.1
- Repositorio del proyecto: https://github.com/dakshpanchal22/ai-lab
- Writeup del experimento: https://github.com/dakshpanchal22/ai-lab/blob/main/experiments/001-arrax-5-1/README.md
- Codigo del experimento: https://github.com/dakshpanchal22/ai-lab/tree/main/experiments/001-arrax-5-1
- Demo en navegador: https://dakshpanchal22.github.io/ai-lab/
- Dataset tiny_shakespeare: https://huggingface.co/datasets/tiny_shakespeare (referenciado en las etiquetas del modelo)
