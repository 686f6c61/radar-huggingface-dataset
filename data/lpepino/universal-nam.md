# lpepino/universal-nam

## Resumen

UniversalNAM (v6) es un modelo de modelado neuronal de amplificadores de guitarra desarrollado por Leonardo Pepino, publicado bajo el identificador `lpepino/universal-nam` en Hugging Face. Su propuesta principal es comprimir 3.258 amplificadores distintos en una unica red WaveNet causal dilatada de 23 capas con 16 canales y solo 47.000 parametros en la ruta de audio, condicionada mediante un embedding aprendido de 192 dimensiones por amplificador.

El modelo se distingue de las capturas individuales de Neural Amp Modeler (NAM), que requieren un fichero por amplificador, al ofrecer un unico peso compartido capaz de emular cualquier amplificador del conjunto usando su embedding como condicionamiento. Incorpora un hypernetwork que genera los parametros de la red a partir del embedding, asi como una base de plantillas CondConv-64 plegada para el motor de inferencia en tiempo real.

Es relevante porque demuestra que un emulador universal de amplificadores puede ejecutarse en tiempo real con un 6,3 % de un nucleo x86 a 48 kHz y bloques de 256 muestras, con paridad numerica frente a PyTorch de -109,88 dB. El repositorio ocupa 0,1 GB e incluye tanto el binario compacto `model_v6.nam3` para el motor C++20 como el checkpoint limpio de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WaveNet causal dilatada (FiLMA2WaveNet), 23 capas, 16 canales, hypernetwork + CondConv |
| Parametros totales | no disponible (ruta de audio: 47K parametros; hypernetwork y embeddings: no disponibles de forma agregada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable (modelo de audio en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable (modelo de audio); idiomas no disponibles en la model card |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), binario compacto `.nam3` |

## Arquitectura y entrenamiento

UniversalNAM v6 combina una WaveNet causal dilatada de 23 capas y 16 canales con un mecanismo de condicionamiento por embedding de amplificador de dimension 192. Un hypernetwork de dimension oculta H = 1024 genera los parametros FiLM de la red de audio a partir del embedding, y una base de plantillas CondConv-64 (M = 64) proporciona pesos convolucionales plegados de bajo rango para el motor en tiempo real. El checkpoint de PyTorch se denomina `v6_autodecoder_ep440.pt` e incluye la tabla de embeddings `Z*` de dimensiones 3258 x 192, entrenada hasta la epoca 440.

Los datos de entrenamiento provienen de capturas NAM de la comunidad alojadas en TONE3000, destiladas en un espacio unico de 3.258 amplificadores unicos. La model card no detalla el numero total de tokens ni la composicion exacta del dataset, ni indica si se emplearon tecnicas de RLHF o DPO (no disponibles). El modelo es un autoencoder con decodificador WaveNet condicionado, y el motor C++20 (`nam3_sim` / `nam3_web`) implementa la inferencia en streaming con una discrepancia maxima absoluta de 1,52e-6 frente a PyTorch.

## Capacidades

- Emulacion de amplificadores de guitarra: modelado del timbre de 3.258 amplificadores distintos mediante un unico modelo condicionado por embedding.
- Procesado de audio en tiempo real: inferencia en streaming con bloques de 256 muestras a 48 kHz.
- Emulacion polifonica: evaluado especificamente con acordes de potencia de guitarra electrica (power chords).
- Seleccion de amplificador mediante embedding: el usuario selecciona el amplificador objetivo indexando la tabla `3258 x 192`.
- Exploracion interactiva: el blog del autor incluye un explorador UMAP 2D interactivo con las coordenadas reales de los 3.258 amplificadores.
- Inferencia en dos entornos: motor C++20 propio y libreria PyTorch (`FiLMA2WaveNet`).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo especificamente de procesamiento de audio.

## Casos de uso

- Plugin de amplificador en tiempo real para DAWs: el motor C++20 ejecuta la inferencia con un 6,3 % de un nucleo x86, lo que permite cargar el modelo en un plugin de audio con latencia de bloque de 256 muestras sin sobrecarga apreciable de CPU.
- Pedalboard hardware o firmware embebido: la model card menciona firmware C++20 y un binario compacto de ~40 MB, adecuado para dispositivos con recursos limitados que necesiten simular amplificadores sin almacenar 3.258 ficheros individuales.
- Exploracion y descubrimiento de tonos: el explorador UMAP interactivo con coordenadas 2D reales permite navegar visualmente el espacio de los 3.258 amplificadores para encontrar timbres similares.
- Produccion musical con conmutacion de amplificadores: un unico peso cargado en memoria permite cambiar de amplificador en tiempo real cambiando el embedding, sin recargar modelos.
- Investigacion sobre modelado neuronal de audio: la paridad de -109,88 dB entre C++20 y PyTorch y el checkpoint limpio de PyTorch facilitan la reproducibilidad y la extension del metodo a otros instrumentos.
- Evaluacion de la diversidad timbrica de capturas de la comunidad: la metrica `stdR` (0,995x) y el benchmark de calibracion NAM (`v3_0_0`) permiten medir la fidelidad de un emulador universal frente a capturas individuales.
- Aplicaciones de bajo consumo en tiempo real: el uso de 6,3 % de CPU en bloques de 256 muestras a 48 kHz hace viable desplegar la emulacion en sistemas embebidos o en movil.

## Benchmarks y rendimiento

Resultados publicados en la model card para los 3.258 amplificadores en la epoca 440:

| Benchmark | Median shift-ESR | % < -10 dB | % < -6 dB | MR-STFT | Timbre Diversity (stdR) |
|---|---|---|---|---|---|
| Sonda de calibracion NAM (`v3_0_0`) | -15,44 dB | 86,5 % | 96,4 % | no disponible | no disponible |
| Acordes de potencia de guitarra electrica polifonica | -14,73 dB | no disponible | 96,4 % | 0,690 | 0,995x |

Datos adicionales de rendimiento:

| Metrica | Valor |
|---|---|
| Paridad streaming C++20 vs PyTorch | -109,88 dB (max_abs_err = 1,52e-6) |
| Uso de CPU en tiempo real | 6,3 % de un nucleo x86, bloques de 256 muestras a 48 kHz |

No se incluyen comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La ruta de audio tiene 47K parametros y el checkpoint completo ocupa ~40 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican. El modelo esta disenado para inferencia en CPU en tiempo real (6,3 % de un nucleo x86 a 48 kHz).
- Cabe en GPU consumer: si, dado que el checkpoint es de ~40 MB y la ruta de audio es minima; no se han publicado requisitos minmos concretos.
- Opciones de despliegue: motor C++20 propio (`nam3_sim`, `nam3_web`) y libreria PyTorch (`FiLMA2WaveNet`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput estimados: latencia de bloque de 256 muestras a 48 kHz; uso de CPU del 6,3 % en un nucleo x86. No se publican cifras de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniversalNAM (v6) | WaveNet dilatada + hypernetwork | 47K ruta de audio; embedding 192-d | 3.258 amplificadores en un unico peso | MIT | Hugging Face + GitHub |
| Captura NAM individual (`.nam`) | WaveNet | no disponible | 1 amplificador por fichero | MIT (formato NAM) | TONE3000 |
| Neural Amp Modeler (NAM) core | WaveNet | no disponible | Requiere un fichero por amplificador | MIT | GitHub |

La diferencia clave frente a las capturas individuales de NAM es que UniversalNAM agrupa 3.258 amplificadores en un unico modelo de 47K parametros de ruta de audio, evitando el coste de almacenar y cargar un fichero por amplificador. No se dispone de benchmarks comparativos directos con otros emuladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para emulacion de amplificadores de guitarra a partir de capturas NAM de TONE3000; no es un modelo de proposito general y no cubre otras tareas de audio.
- La model card no documenta sesgos de generacion ni tasas de alucinacion, que no son aplicables en el sentido habitual a un emulador de audio, pero si existe riesgo de artefactos o desviaciones en amplificadores poco representados en el conjunto de 3.258.
- Los datos de entrenamiento provienen de capturas de la comunidad, cuya calidad y cobertura no se detallan; el rendimiento en amplificadores raros o con capturas escasas puede degradarse, aunque no se publican cifras por amplificador.
- Los nombres de amplificadores, altavoces y pedales en los metadatos son marcas de sus propietarios, heredadas de las capturas de TONE3000 y usadas solo con fines descriptivos y de investigacion.
- El modelo no esta afiliado ni respaldado por fabricantes de equipos musicales ni por Google DeepMind; es un proyecto personal de investigacion.
- Licencia MIT: permite uso comercial, pero debe mantenerse el aviso de copyright y el texto de la licencia.
- No se redistribuyen ficheros `.nam` originales de terceros.
- No se documentan tipos de cuantizacion ni requisitos de VRAM concretos, lo que limita la planificacion de despliegues en entornos no x86.

## Enlaces

- Hugging Face: https://huggingface.co/lpepino/universal-nam
- Blog con explorador UMAP de 3.258 amplificadores: https://leonardopepino.latentsound.com/blog/2026/universal-nam/
- Repositorio de entrenamiento, inferencia y firmware C++20: https://github.com/mrpep/universal-nam
- TONE3000 (fuente de las capturas NAM): https://www.tone3000.com/
