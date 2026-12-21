# FastFlowLM/Muse-Glimmer-1.5-30B-DFlash2-NPU2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-NPU2 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2 publicado por FastFlowLM, derivado del modelo principal meta-models/Muse-Glimmer-1.5-30B-assistant (revision `f8417c12`). No es un modelo autonomo: funciona como segunda mitad del tag `muse-glimmer1.5-dflash2:30b` de FastFlowLM (`flm`), cuyos pesos principales son el paquete `muse-glimmer1.5:30b` (Muse-Glimmer-1.5-30B-NPU2). Su proposito es acelerar la decodificacion del modelo principal en la NPU AMD Ryzen AI (XDNA 2) mediante propuestas de tokens que el modelo principal verifica.

El borrador consta de 5 capas de ventana deslizante (ventana 2.048), tamano oculto 6.656, FFN 19.968 y 32 cabezas de consulta / 8 de clave-valor de 128 dimensiones, con convoluciones dinamicas de dos tomas (grupo 16) y un selector de candidatos (top 16, rango 256). Lee caracteristicas del modelo principal tras las capas 2, 14, 26, 38 y 50. El paquete ocupa 1,9 GB en el formato propietario `q4nx` de FLM, con cuantizacion Q4_K repackeada sin recuantizar, y requiere FLM >= v1.0.17.

Su relevancia radica en el rendimiento: sobre una mezcla de 104 prompts, el tag completo decodifica 2,50x mas rapido que `muse-glimmer1.5:30b` (8,72 frente a 3,48 tokens/s de media), con hasta 4,14x en matematicas y 3,78x en llamadas a herramientas, manteniendo la misma precision del modelo principal (KL medio de 0,0244 frente a 0,0238 y coincidencia top-1 del 95,0 % frente a 95,1 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash 2 (5 capas de ventana deslizante, ventana 2.048) |
| Parametros totales | no disponible (el repo pesa 1,9 GB en Q4_K) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (el valor por defecto); el borrador ve solo los ultimos 2.048 tokens |
| Tipos de cuantizacion | Q4_K (matrices de capa repackeadas de la release de Meta) y BF16 (norms, tensores de convolucion dinamica y selector) |
| Idiomas soportados | no disponibles en la ficha; la evaluacion incluye chino, japones y coreano |
| Licencia | apache-2.0, con la politica de uso de Meta (`USAGE_POLICY.md`) |
| Formato de pesos | `q4nx` (formato propietario de FLM, no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa disenado para acompanar a Muse Glimmer 1.5 30B. Consta de 5 capas con atencion de ventana deslizante de 2.048 tokens, tamano oculto de 6.656, FFN de 19.968 y 32 cabezas de consulta frente a 8 de clave-valor de dimension 128. Incorpora convoluciones dinamicas de dos tomas (grupo 16) y un selector de candidatos con top 16 y rango 256. El borrador lee las caracteristicas del modelo principal tras las capas 2, 14, 26, 38 y 50, y su proyeccion de salida reutiliza el `lm_head` del modelo principal restringido a las filas de `draft_vocab.txt` (65.536 ids de token).

Meta entreno el borrador para pesos de 4 bits mediante entrenamiento consciente de cuantizacion (quantization-aware training) y lo publico como Q4_K en el repositorio GGUF `meta-models/Muse-Glimmer-1.5-30B-GGUF` (archivo `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, revision `916bf4e6`). Este paquete repackea esos pesos para la NPU sin recuantizar, por lo que no se emplea matriz de importancia. En cada paso, el borrador propone 7 tokens en una pasada y el modelo principal verifica el ultimo token y las 7 propuestas en una pasada de 8 filas en la NPU, conservando el prefijo mas largo con el que coincide mas un token propio (entre 1 y 8 tokens por paso, unos 3,2 de media). Las matrices del borrador, la atencion y la proyeccion de salida, las 52 capas de verificacion y el `lm_head` de 8 filas se ejecutan en la NPU; las convoluciones dinamicas, el selector y la contabilidad de tokens aceptados corren en CPU.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas delegando en el modelo principal; el borrador no genera respuestas por si mismo.
- Soporte de tool calling / function calling, con las mismas garantias que `muse-glimmer1.5:30b`: muestreo, penalizaciones y gramaticas de `tool_choice` / `response_format` se aplican a cada posicion verificada.
- Soporte de agentes y razonamiento multi-paso, incluido el modo de razonamiento (`reasoning_effort`) del modelo principal.
- Entrada de imagen y video (pipeline `image-text-to-text`), heredada del modelo principal.
- Capacidades multilingues, con evaluacion especifica en chino, japones y coreano.
- Decodificacion especulativa con caida automatica a decodificacion token a token cuando la respuesta resulta impredecible (menos tokens por paso tras 8 pasos, con umbral mas alto en contexto largo).
- Modo de desactivacion de especulacion mediante `FLM_DISABLE_SPECULATION=1`, que carga el borrador pero decodifica un token cada vez.

## Casos de uso

- Aceleracion de matematicas en produccion: el borrador eleva el rendimiento de 3,5 a 14,4 tokens/s (4,14x) en tareas matematicas, por lo que es adecuado para servicios de resolucion de problemas donde la latencia de decodificacion es el cuello de botella.
- Agentes con tool calling: con 13,1 tokens/s frente a 3,5 (3,78x), reduce el tiempo de respuesta en flujos de agentes que encadenan llamadas a herramientas y requieren varias iteraciones por turno.
- Extraccion y salida estructurada: 11,2 tokens/s frente a 3,5 (3,20x) en extraccion y salidas estructuradas, util para pipelines de parseo de documentos con gramaticas de `response_format`.
- Asistencia de codigo en IDE: 9,8 tokens/s frente a 3,5 (2,82x) en generacion de codigo, y 9,2 frente a 3,5 (2,64x) con razonamiento activado, adecuado para autocompletado y generacion de funciones en local sobre NPU.
- Chat multi-turno: 8,1 tokens/s frente a 3,5 (2,31x) en conversacion, con el mismo tiempo hasta el primer token (dentro del 2 %), lo que permite un asistente conversacional local en hardware Ryzen AI.
- Resumen de documentos largos: en contextos de 7k a 14k tokens mantiene ventajas de 1,6x a 2,4x (6,3-8,1 tokens/s a 7k y 5,4-7,6 tokens/s a 14k) para resumen y extraccion de listas sobre textos extensos.
- Redaccion creativa: 6,1 tokens/s frente a 3,5 (1,76x), aunque es el grupo con menor ganancia por la impredecibilidad del texto.

## Benchmarks y rendimiento

Precision del borrador frente al modelo BF16 (profesor forzado, top-20 logprobs, 3.579 posiciones sobre 8 familias de tareas):

| Modelo | KL medio frente a BF16 | Coincidencia top-1 |
|---|---:|---:|
| `muse-glimmer1.5-dflash2:30b` | 0,0244 | 95,0 % |
| `muse-glimmer1.5:30b` | 0,0238 | 95,1 % |

Velocidad en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, FLM v1.0.17, modo de energia Performance, decodificacion greedy, 104 prompts de 256 a 384 tokens nuevos:

| Grupo | Prompts | `muse-glimmer1.5:30b` (tok/s) | `muse-glimmer1.5-dflash2:30b` (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|
| Matematicas | 12 | 3,5 | 14,4 | 4,14x |
| Tool calls | 8 | 3,5 | 13,1 | 3,78x |
| Matematicas (thinking on) | 8 | 3,5 | 13,0 | 3,75x |
| Extraccion / salida estructurada | 12 | 3,5 | 11,2 | 3,20x |
| Codigo | 12 | 3,5 | 9,8 | 2,82x |
| Codigo (thinking on) | 6 | 3,5 | 9,2 | 2,64x |
| Documentos largos (2-3,5k tokens) | 8 | 3,4 | 8,1 | 2,37x |
| Chat | 12 | 3,5 | 8,1 | 2,31x |
| Chat (thinking on) | 6 | 3,5 | 7,8 | 2,23x |
| Redaccion creativa | 10 | 3,5 | 6,1 | 1,76x |
| Chino / japones / coreano | 10 | 3,5 | 5,5 | 1,57x |
| Total (104 prompts) | 104 | 3,48 | 8,72 | 2,50x |

Contexto largo (resumen y listado de personajes de un fragmento de novela, maximo 512 tokens nuevos):

| Contexto | `muse-glimmer1.5:30b` (tok/s) | `muse-glimmer1.5-dflash2:30b` resumen / listado (tok/s) | Aceleracion |
|---|---:|---:|---:|
| 7k tokens | 3,4 | 6,3 / 8,1 | 1,9x / 2,4x |
| 14k tokens | 3,3 | 5,4 / 7,6 | 1,6x / 2,3x |

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el paquete esta disenado para la NPU AMD Ryzen AI (XDNA 2) con memoria DRAM compartida. El archivo de pesos ocupa 1,91 GB (`dflash_weight.q4nx`) mas 0,4 MB de `draft_vocab.txt`.
- GPU recomendadas: no disponible; el formato `q4nx` no es cargable por otros runtimes. El hardware de referencia es AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM).
- Cabe en GPU de consumo: no, al menos en el formato publicado; solo funciona en NPU XDNA 2 mediante FLM.
- Opciones de despliegue: FastFlowLM (`flm`) >= v1.0.17, con `flm pull muse-glimmer1.5-dflash2:30b`, `flm run muse-glimmer1.5-dflash2:30b` o `flm serve muse-glimmer1.5-dflash2:30b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 8,72 tokens/s de media en el conjunto de 104 prompts (frente a 3,48 del modelo base); tiempo hasta el primer token identico al de `muse-glimmer1.5:30b` dentro del 2 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-NPU2 (este) | no disponible (borrador de 5 capas; repo de 1,9 GB) | 32.768 (ventana del borrador 2.048) | 8,72 tok/s en 104 prompts; KL 0,0244 | apache-2.0 + politica de uso de Meta | Solo FLM en NPU XDNA 2 |
| Muse-Glimmer-1.5-30B-NPU2 (`muse-glimmer1.5:30b`) | no disponible | 32.768 | 3,48 tok/s en 104 prompts; KL 0,0238 | apache-2.0 + politica de uso de Meta | Solo FLM en NPU XDNA 2 |
| Muse-Glimmer-1.5-30B-GGUF (pesos principales y borrador) | no disponible | no disponible | no disponible | apache-2.0 + politica de uso de Meta | GGUF para runtimes compatibles |

## Limitaciones y advertencias

- El modelo no funciona de forma autonoma: requiere el paquete principal `muse-glimmer1.5:30b` y el runtime FLM >= v1.0.17; los archivos `q4nx` no se pueden cargar en otros runtimes.
- La ventana del borrador es de solo 2.048 tokens, por lo que las ganancias de velocidad disminuyen en contextos largos (de 2,4x a 7k tokens hasta 1,6x a 14k tokens).
- La verificacion de 8 filas redondea de forma ligeramente distinta a la decodificacion token a token, por lo que las respuestas greedy pueden diferir de `muse-glimmer1.5:30b` en empates cercanos.
- `draft_vocab.txt` restringe las propuestas a 65.536 ids de token; esto afecta solo a la frecuencia de aceptacion, no a la salida final, que el modelo principal verifica sobre el vocabulario completo de 202.048 tokens.
- La licencia apache-2.0 viene acompanada de la politica de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de un despliegue comercial.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni idiomas soportados en la informacion disponible.
- El rendimiento reportado corresponde a un unico hardware (Ryzen AI MAX+ PRO 395) y a una version concreta de FLM; no hay datos de otros equipos.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Muse-Glimmer-1.5-30B-DFlash2-NPU2
- Modelo principal: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Paquete principal NPU2: https://huggingface.co/FastFlowLM/Muse-Glimmer-1.5-30B-NPU2
- Repositorio GGUF de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Runtime FastFlowLM: https://github.com/ROCm/FastFlowLM
