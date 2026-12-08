# changh95/Qwen4-35B-A3B-p300x2

## Resumen

Qwen4-35B-A3B-p300x2 es un port de inferencia del modelo Qwen4-35B-A3B de Qwen (Alibaba) para hardware Tenstorrent Blackhole, publicado por el usuario changh95. No se trata de un modelo entrenado desde cero, sino de un paquete de despliegue que incluye los pesos de los expertos enrutados cuantizados a GPTQ BF4, los binarios compilados de tt-lab (runtime C++ bare-metal de Tenstorrent) y los scripts de servicio. El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token.

La arquitectura del modelo base combina 30 capas de atencion lineal gated-delta-net con 10 capas de atencion dispersa dotadas de un indexador de bloques aprendido. Emplea 256 expertos enrutados (top-8) mas un experto compartido, embeddings n-gram con hash (PLE) y una ventana de contexto nativa de 1.048.576 tokens. El paquete esta pensado para ejecutarse en un QuietBox 2 con cuatro chips Blackhole (2 x p300c), cada uno responsable de una cuarta parte de cada matriz.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B (MoE de 35B con contexto de un millon de tokens y licencia Apache-2.0); por otro, describe un port de inferencia muy especifico para hardware no-GPU, con decodificacion especulativa DFlash2 en dispositivo y un servidor compatible con la API de OpenAI. El repositorio tiene 18,1 GB y fue creado el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas de atencion lineal gated-delta-net + 10 capas de atencion dispersa con indexador de bloques aprendido |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Expertos enrutados en GPTQ BF4 (rejilla BF4 de Tenstorrent); pesos densos en BFP8; checkpoint original sin cuantizar disponible aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint original (106 GB) + overlay `gptq-bf4-experts/` (17 GB) en formato propio de tt-lab; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas. Treinta de ellas usan atencion lineal gated-delta-net (un mecanismo recurrente de estado finito que reduce el coste cuadratico de la atencion) y diez usan atencion dispersa con un indexador de bloques aprendido que selecciona que bloques de clave-valor atender. El enrutamiento emplea 256 expertos con top-8 mas un experto compartido siempre activo, y los embeddings n-gram con hash (PLE) se materializan en una tabla de 41 GB que el runtime mantiene cacheada en RAM del host.

El paquete de changh95 no entrena ni ajusta el modelo: toma el checkpoint oficial (revision `c06f0c19`) y cuantiza unicamente los expertos enrutados a GPTQ sobre la rejilla BF4 de Tenstorrent. El resto de pesos se mantiene en el checkpoint original y se empaqueta en BFP8 al arrancar. La innovacion tecnica del port es tt-lab, un unico programa C++ sin framework ni libreria de computo entre el modelo y los chips, con firmware persistente en cada tile Tensix y un modelo host bit-exacto de la aritmetica del dispositivo. Para peticiones greedy se usa decodificacion especulativa DFlash2 ejecutada en el propio dispositivo, con salida identica token a token a la decodificacion greedy plana. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de razonamiento configurable mediante el parametro `reasoning_effort` (valores como `off`).
- Razonamiento matematico y resolucion de problemas verificables (el paquete incluye evaluacion sobre el conjunto de test de GSM8K).
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens nativos, con recuperacion de informacion en posiciones lejanas (el paquete incluye una prueba de aguja en el pajar, needle).
- Servicio de chat compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Decodificacion especulativa DFlash2 en dispositivo para peticiones greedy, con salida identica a la decodificacion greedy.
- Prefill en paralelo de pipeline a partir de 512 tokens: cada chip ejecuta entre 9 y 11 de las 40 capas sobre su propia copia y pasa el residual al siguiente chip por PCIe peer-to-peer.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la informacion proporcionada).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de hardware Tenstorrent en produccion: el paquete permite medir el rendimiento real de un MoE de 35B sobre cuatro chips Blackhole, con un servidor OpenAI-compatible listo para benchmarks internos.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite ingerir libros completos, expedientes o bases de codigo en una sola peticion, util para resumen y extraccion de informacion en un unico paso.
- Recuperacion en contexto masivo (needle in a haystack): el paquete incluye explicitamente una prueba de aguja en el pajar, lo que lo hace adecuado para validar la fidelidad del modelo en contextos de cientos de miles de tokens antes de desplegarlo en tareas de auditoria documental.
- Inferencia determinista en entornos regulados: la decodificacion especulativa DFlash2 produce exactamente la misma salida que la decodificacion greedy, lo que permite usar aceleracion sin perder reproducibilidad token a token.
- Razonamiento matematico verificable: el modelo base esta evaluado sobre GSM8K y el paquete incluye los scripts de evaluacion, por lo que sirve para validar pipelines de razonamiento paso a paso en un entorno controlado.
- Prototipado de asistentes conversacionales sobre hardware no-GPU: el servidor compatible con la API de OpenAI permite conectar clientes existentes (chatbots, IDE, herramientas internas) sin adaptar el codigo al backend Tenstorrent.
- Investigacion en portabilidad de modelos: al publicarse junto a un port alternativo sobre tt-metal/ttnn (`changh95/Qwen4-35B-A3B`), sirve para comparar dos stacks de inferencia (tt-lab bare-metal frente a tt-metal) sobre el mismo modelo y los mismos pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete incluye un script de evaluacion de release (`eval/ttlab_release_eval.sh`) y un archivo `TABLE.md` con los numeros de esa evaluacion, pero los valores concretos no aparecen en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- Hardware especifico: QuietBox 2, o cualquier host con cuatro chips Blackhole (PCI `1e52:b140`) conectados por PCIe y con los enlaces Ethernet entre ellos; requiere el driver del kernel de Tenstorrent y `tt-smi`.
- Host: Linux x86-64, con 128 GiB de RAM o mas. El checkpoint se mapea en memoria, la tabla PLE de 41 GB se cachea y unos 20 GB permanecen residentes.
- Disco: aproximadamente 125 GB (17 GB del repositorio, 106 GB del checkpoint y 0,8 GB del drafter).
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta sobre la memoria de los chips Blackhole y la RAM del host, no sobre GPU.
- GPU: no se usa GPU. El paquete no esta pensado para A100, H100 ni RTX 4090.
- Opciones de despliegue: `serve.sh` (lanzador con comprobaciones previas) o directamente `tt-lab qwen4 serve` con los flags `--device --chips 4 --transport auto --full --ple-preload --context N`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Arranque: el servidor esta listo unos 40 s despues del inicio con la cache de pagina caliente; el primer arranque tras un reinicio lee el checkpoint de 106 GB y cachea la tabla PLE de 41 GB, lo que tarda mas. El empaquetado de pesos tarda unos 25 s con el binario AVX-512.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-p300x2 (este) | 35B / 3B | 1.048.576 | Apache-2.0 | Port para Tenstorrent Blackhole, repo de 18,1 GB |
| Qwen4-35B-A3B (modelo base) | 35B / 3B | 1.048.576 | Apache-2.0 | Checkpoint oficial en Hugging Face, 106 GB |
| Qwen4-35B-A3B (port tt-metal/ttnn) | 35B / 3B | 1.048.576 | Apache-2.0 | Publicado por el mismo autor como `changh95/Qwen4-35B-A3B` |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El paquete solo sirve para un usuario a la vez; no es un servidor multiusuario ni apto para produccion con concurrencia.
- Requiere hardware Tenstorrent Blackhole (cuatro chips) y un host con al menos 128 GiB de RAM y unos 125 GB de disco; no se puede ejecutar en GPU convencional ni en CPU.
- La cuantizacion GPTQ BF4 de los expertos enrutados puede introducir degradacion respecto al checkpoint original; no se documenta la magnitud de esa perdida en la informacion disponible.
- El modelo base puede alucinar y presentar sesgos; no se documentan sesgos conocidos especificos en la informacion proporcionada.
- Los idiomas soportados no estan declarados, por lo que no se puede garantizar un comportamiento multilingue uniforme.
- La licencia Apache-2.0 permite uso comercial, pero el paquete depende de software de Tenstorrent (tt-lab, driver del kernel) cuyas condiciones deben verificarse por separado.
- El servidor necesita un reinicio de los chips (`--reset`) si tt-metal o ttnn los han usado desde el ultimo reset, lo que anade friccion operativa.
- El primer arranque tras reiniciar es lento (lectura de 106 GB y cacheo de la tabla PLE de 41 GB), lo que desaconseja despliegues con arranques frecuentes.
- La informacion sobre tool calling, agentes y capacidades multimodales no esta disponible; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/Qwen4-35B-A3B-p300x2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Port alternativo sobre tt-metal/ttnn: https://huggingface.co/changh95/Qwen4-35B-A3B
- Repositorio tt-lab de Tenstorrent: https://github.com/tenstorrent/tt-lab
- Compilador de firmware SFPI: https://github.com/tenstorrent/sfpi
