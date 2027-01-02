# FermionResearch/Neutrino-0.6B

## Resumen
Neutrino-0.6B es un modelo de lenguaje de 596 millones de parametros desarrollado por FermionResearch, concebido como modelo borrador (*draft*) para decodificacion especulativa frente a su hermano mayor Neutrino-8B. No es un asistente conversacional: carece de ajuste para chat, de seguimiento de instrucciones y de soporte de tool calling; su funcion es proponer tokens que el verificador de 8B acepta o rechaza, de modo que la salida final es identica a la de una decodificacion normal del 8B mientras aumenta el rendimiento.

Deriva del modelo base Qwen/Qwen3-0.6B y se distribuye bajo licencia Apache 2.0 en un contenedor propietario de 327,7 MB (`neutrino-0.6b_v4.bin`) con transporte comprimido sin perdida de 237,7 MB. Su contexto declarado es de 40.960 tokens y su vocabulario de 151.936 entradas, identico al del 8B, requisito imprescindible para que el borrador sea compatible con el verificador.

Su relevancia ahora reside en que permite acelerar un modelo de 8B en hardware modesto: segun el autor, alcanza 225-236 tok/s sobre los nucleos de CPU de un Apple M5 de 16 GB ejecutando borrador y verificador en un mismo proceso.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | trtc_v4 (tipo de modelo registrado por el paquete `fermion-research`; detalles internos no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `neutrino-0.6b_v4.bin`; transporte comprimido `.tv4z`; GGUF (`gguf/neutrino-0.6b-base-fv5.gguf`); pack MLX para Apple Silicon |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura `trtc_v4`, un tipo de modelo no estandar que requiere el paquete `fermion-research` registrado mediante `import fermion` antes de cargarlo con Transformers. El repositorio no incluye `auto_map`, por lo que `trust_remote_code=True` no resuelve la carga. Los pesos se empaquetan en un contenedor binario propio ejecutado por los binarios nativos `fermion-run-*` incluidos en el repo, que sirven tanto para este modelo como para Neutrino-8B.

El entrenamiento se ha orientado a la coincidencia con las elecciones de siguiente token de Neutrino-8B; el autor indica que los pesos estan entrenados para estar de acuerdo con el verificador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. La innovacion tecnica destacable es su papel como borrador en decodificacion especulativa: bajo decodificacion greedy, el muestreo del borrador no altera la salida emitida, solo el rendimiento.

## Capacidades
- Generacion de texto como modelo base (*completion engine*), sin plantilla de chat.
- Decodificacion especulativa como borrador de Neutrino-8B, con salida token-identica a la decodificacion simple del 8B bajo greedy.
- Contexto de 40.960 tokens con vocabulario de 151.936 entradas alineado con Neutrino-8B.
- Ejecucion en un unico proceso junto al verificador.
- No soporta chat, seguimiento de instrucciones, tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Aceleracion de inferencia de Neutrino-8B en produccion: emparejado con el 8B bajo decodificacion greedy, el borrador propone secuencias que el verificador valida y la salida permanece token-identica, de modo que se mejora el throughput sin cambiar el resultado.
- Servicio de baja latencia en portatiles Apple Silicon: segun el autor, alcanza 225-236 tok/s en los nucleos de CPU de un M5 de 16 GB, lo que permite ejecutar el par 0.6B/8B en equipos sin GPU dedicada.
- Autocompletado y generacion de codigo o texto en entornos locales: al ser un modelo base, se usa de forma posicional y con decodificacion greedy para tareas de continuacion developer-facing, no para dialogos.
- Evaluacion comparativa en pipelines de investigacion: sirve para medir la aceptacion del borrador y calibrar estrategias de decodificacion especulativa sobre un modelo 8B verificador.
- Integracion en llama.cpp: el pack GGUF `neutrino-0.6b-base-fv5.gguf` funciona como fichero borrador de la decodificacion especulativa de llama.cpp contra el pack de 8B.
- Ejecucion embebida en CI o scripts por lotes: el contenedor de ~0,3 GB y los binarios nativos permiten integraciones ligeras sin descargar el 8B completo para pruebas de infraestructura.
- Investigacion sobre destilacion o acuerdo entre modelos: dado que los pesos estan entrenados para imitar las elecciones de Neutrino-8B, resulta interesante para estudiar la alineacion de distribuciones entre verificador y borrador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion | 225-236 tok/s | Nucleos de CPU de Apple M5 de 16 GB con el par borrador/verificador, segun el autor |
| Tamano del contenedor | 327.719.836 bytes | `neutrino-0.6b_v4.bin` |
| Tamano comprimido | 237.696.073 bytes (72,5 % del contenedor) | `neutrino-0.6b_v4.tv4z`, sin perdida |

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; un modelo denso de 596M parametros requiere en torno a 1,2 GB en fp16 y en torno a 0,4-0,5 GB en cuantizacion de 4 bits, estimaciones no confirmadas por el autor.
- GPU recomendadas: no especificadas; el autor destaca ejecucion en CPU de Apple M5 (16 GB) y dispone de pack MLX para Apple Silicon.
- Consumer GPU: dado su tamano, es previsible que quepa en cualquier GPU de consumo con 2-4 GB o mas de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: binarios nativos `fermion-run-macos-arm64` y `fermion-run-linux-x64` (incluidos en el repo), motor pip `fermion-research[torch]`, Transformers con `import fermion`, llama.cpp mediante el pack GGUF y MLX en Apple Silicon.
- Latencia y throughput: 225-236 tok/s en CPU de Apple M5 (16 GB) segun el autor; el resto de configuraciones, no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-0.6B | 596 M | 40.960 | Borrador para 8B | Apache 2.0 | Hugging Face, contenedor propio, GGUF, MLX |
| Qwen/Qwen3-0.6B (modelo base) | ~0,6 B | no disponible | Modelo base generalista | no disponible en la informacion proporcionada | Hugging Face |
| Neutrino-0.6B-Chat | no disponible | no disponible | Variante con ajuste de chat | no disponible en la informacion proporcionada | Hugging Face (referenciado por el autor) |

No se dispone de cifras de rendimiento comparadas para establecer diferencias cuantitativas.

## Limitaciones y advertencias
- No es un asistente: carece de ajuste para chat e instrucciones, por lo que no debe usarse en aplicaciones conversacionales; el autor remite a Neutrino-0.6B-Chat.
- En prompts abiertos con decodificacion greedy tiende a repetirse, comportamiento habitual en modelos base de 0,6B; se recomienda muestreo en usos orientados al usuario.
- Su calidad como borrador afecta al throughput, no a la calidad de la salida: bajo greedy el verificador decide siempre.
- Requiere el mismo tokenizador y vocabulario que Neutrino-8B para la decodificacion especulativa.
- La carga en Transformers exige `import fermion` antes de `from_pretrained`; sin el falla la carga de la arquitectura `trtc_v4`.
- Sesgos e idiomas soportados: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: aplicable como modelo base generativo; el autor advierte de repeticiones en greedy, pero no se documentan tasas concretas.
- Los binarios nativos se descargan con permisos 0644 y en macOS pueden requerir `chmod +x` y retirar el atributo `com.apple.quarantine`.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, aunque no se detallan condiciones de atribucion en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/FermionResearch/Neutrino-0.6B
- Neutrino-8B (verificador): https://huggingface.co/fermionresearch/Neutrino-8B
- Neutrino-0.6B-Chat: https://huggingface.co/fermionresearch/Neutrino-0.6B-Chat
