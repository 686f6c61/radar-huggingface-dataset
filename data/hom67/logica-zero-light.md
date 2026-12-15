# Hom67/logica-zero-light

## Resumen

`logica-zero-light` es un modelo de lenguaje experimental publicado por el usuario Hom67 en Hugging Face, identificado como una version ligera del proyecto `logica_zero`. Su caracteristica principal es que la inferencia se ejecuta sin PyTorch: el autor proporciona un motor propio (`light_inference.py`) que solo requiere Python 3 y su biblioteca estandar, con el objetivo declarado de funcionar en telefonos moviles con un consumo de memoria muy reducido (unos 58 MB de pico y 0,16 segundos de carga).

El modelo es extremadamente pequeno: checkpoint de 7.423.812 bytes en formato JSON, vocabulario de 134 caracteres, dimension de modelo (`d_model`) de 256, 4 capas y longitud maxima de 96 caracteres. No utiliza mecanismo de atencion: cada posicion es independiente y la generacion se basa unicamente en el ultimo caracter, por lo que el autor describe la salida de `gen` como experimental y no apta para conversacion.

Su relevancia actual es limitada y de caracter mas bien didactico o de investigacion exploratoria: no hay datos publicados de entrenamiento, benchmarks ni licencia, y el propio autor recomienda usar la herramienta `score` para enrutamiento de habilidades en lugar de la generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sin atencion (cada posicion independiente; prediccion del siguiente caracter a partir del ultimo caracter); tipo exacto (transformer, MLP, etc.) no disponible |
| Parametros totales | No disponible (checkpoint de 7.423.812 bytes en JSON; numero de parametros no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 caracteres (`max_len` = 96; el exceso se trunca) |
| Tipos de cuantizacion | No disponible (checkpoint en JSON; no se declaran formatos cuantizados) |
| Idiomas soportados | No disponible (el ejemplo de generacion usa arabe; el vocabulario tiene 134 caracteres) |
| Licencia | No disponible |
| Formato de pesos | JSON (`checkpoint/gen2_best_light_checkpoint.json`) |

Datos adicionales declarados por el autor: vocabulario de 134 caracteres, `d_model` = 256, 4 capas, carga sin `torch` en aproximadamente 0,16 segundos y pico de memoria de aproximadamente 58 MB. Se incluye un `MANIFEST.sha256` con la huella de cada archivo; la huella del checkpoint es `a44facfb658e8039c7bc33d8e2110a6331989afbf3b0c8c513f6266026a66674`.

## Arquitectura y entrenamiento

La model card indica que el modelo carece de atencion: cada posicion es independiente y la generacion del siguiente caracter depende solo del ultimo caracter. Con `d_model` = 256 y 4 capas, la arquitectura es muy compacta, pero el autor no especifica si se trata de un transformer, un MLP u otra variante, ni detalla el mecanismo exacto de la capa de salida. El checkpoint se almacena como JSON, lo que facilita la carga sin dependencias de PyTorch.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor senala explicitamente que no hay entrenamiento documentado ni indicadores de referencia publicos, y que las cifras reportadas provienen del kernel `logica_zero-gen2-t4`. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a nivel de caracter: el comando `gen` produce texto, pero el autor lo califica de experimental y no de conversacion.
- Puntuacion por habilidad (`score`): asigna una puntuacion a cada habilidad; el ejemplo de la model card muestra `skill_routing` con una diferencia de 0,607.
- Enrutamiento de habilidades: el uso recomendado por el autor es emplear `score` para seleccionar la habilidad adecuada.
- Inferencia sin PyTorch: el motor `light_inference.py` no importa `torch` y funciona con la biblioteca estandar de Python 3.
- Interfaz de linea de comandos (`phone_chat.py`) con los subcomandos `info`, `score` y `gen`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el ejemplo de generacion usa arabe; no se declara cobertura de idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Enrutamiento de habilidades en entornos con recursos muy limitados: usar `score` para decidir que habilidad o modulo activar, aprovechando que la carga ocupa unos 58 MB y no requiere PyTorch.
- Prototipado y pruebas en telefono movil: ejecutar `phone_chat.py info`, `score` y `gen` directamente en un dispositivo movil con Python 3, sin instalar frameworks de aprendizaje profundo.
- Educacion y demostracion de inferencia minima: ilustrar como se carga un checkpoint en JSON y se ejecuta un modelo con la biblioteca estandar, util en cursos o talleres de introduccion.
- Verificacion de integridad de artefactos: usar `MANIFEST.sha256` y `sha256sum -c` en pipelines de distribucion para comprobar que los archivos descargados no se han alterado.
- Evaluacion de modelos experimentales en entornos aislados: servir como banco de pruebas para comparar motores de inferencia sin dependencias externas.
- Integracion en scripts de automatizacion ligeros: invocar `score` desde un script para clasificar cadenas cortas (hasta 96 caracteres) en una de las habilidades definidas por el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de rendimiento es el reportado por el autor para el kernel `logica_zero-gen2-t4`: carga sin `torch` de aproximadamente 0,16 segundos y pico de memoria de aproximadamente 58 MB. No hay cifras de latencia por token, throughput ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor reporta un pico de memoria de aproximadamente 58 MB, compatible con ejecucion en CPU.
- GPU recomendadas: no aplica ni se especifican; el modelo esta disenado para ejecutarse sin PyTorch y en telefono movil.
- Cabe en GPU de consumo: si, en cualquier GPU o incluso en CPU, dado el tamano del checkpoint (7,4 MB) y el pico de memoria declarado.
- Opciones de despliegue: motor propio `light_inference.py` con Python 3 y biblioteca estandar; descarga mediante `git clone` o `hf download` (con `huggingface_hub` instalado con `--no-deps`). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se conoce el tiempo de carga (aproximadamente 0,16 segundos).

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (modelos sin atencion, de nivel caracter y con inferencia sin PyTorch) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo no tiene atencion: cada posicion es independiente y la generacion depende solo del ultimo caracter, por lo que la salida de `gen` es experimental y no constituye una conversacion coherente.
- Longitud maxima de 96 caracteres; cualquier entrada mas larga se trunca.
- No hay datos de entrenamiento documentados ni benchmarks publicos; las cifras reportadas proceden unicamente del kernel `logica_zero-gen2-t4`.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni redistribucion.
- Idiomas soportados no declarados; el vocabulario de 134 caracteres limita la cobertura linguistica.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; dado el caracter experimental del modelo, no es apto para produccion en tareas de generacion.
- El uso recomendado por el autor es `score` para seleccion de habilidades, no la generacion de texto.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Hom67/logica-zero-light
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
