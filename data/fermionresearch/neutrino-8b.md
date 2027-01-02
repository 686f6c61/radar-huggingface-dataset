# FermionResearch/Neutrino-8B

## Resumen
Neutrino-8B es un modelo de chat de 8.190.735.360 par\u00e1metros desarrollado por FermionResearch, derivado de Qwen/Qwen3-8B y publicado bajo licencia Apache 2.0. Su principal propuesta es de empaquetado: todo el modelo se distribuye en un \u00fanico contenedor binario de 3.875.404.812 bytes (3,9 GB; 2,56 GB en el transporte comprimido sin p\u00e9rdida `.tv4z`) que se carga como modelo nativo de `transformers` mediante una \u00fanica llamada a `from_pretrained`.

El modelo se ejecuta con el mismo contenedor en CPU (binarios nativos para macOS arm64 y Linux x86-64), en Apple silicon v\u00eda MLX, en GPU NVIDIA y a trav\u00e9s de herramientas de llama.cpp mediante el paquete GGUF incluido. Mantiene la longitud de contexto de 40.960 tokens y el vocabulario de 151.936 tokens del tokenizador de Qwen3-8B.

Su relevancia actual radica en el formato `trtc_v4`, un tipo de arquitectura registrado en tiempo de importaci\u00f3n por el paquete `fermion-research`, y en que es un modelo no-thinking: se distribuye y eval\u00faa con las etiquetas think desactivadas (`enable_thinking=False`). Con 15.570 descargas y 90 likes, resulta interesante para quien necesite desplegar un modelo de chat de 8B con requisitos de memoria reducidos en CPU o consumer GPU sin recurrir a cuantizaciones GGUF externas.

## Especificaciones tecnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | `trtc_v4` (tipo de modelo registrado por el paquete `fermion-research`; family transformer, detalles internos no disponibles) |
| Par\u00e1metros totales | 8.190.735.360 |
| Par\u00e1metros activos | No aplica (no es MoE seg\u00fan la informaci\u00f3n disponible) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizaci\u00f3n | Contenedor propietario `trtc_v4` (binario de 3,9 GB); empaquetado GGUF `fv5`; sin lista expl\u00edcita de niveles de cuantizaci\u00f3n |
| Idiomas soportados | No disponible (el Hub no declara idiomas; hereda el tokenizador de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `neutrino-8b_v4.bin`, transporte `.tv4z`, GGUF (`gguf/neutrino-8b-fv5.gguf`), MLX (`mlx/`) y ruta PyTorch/transformers |

Datos adicionales de distribuci\u00f3n:

| Artefacto | Bytes | SHA-256 |
|---|---:|---|
| `neutrino-8b_v4.bin` | 3.875.404.812 | `016c6f362ad237a8cf4043601efbc1e766574f76ea58691e78fdef51b4155fa0` |
| `neutrino-8b_v4.tv4z` | 2.559.836.297 | `83ec7a52bd6733e66fb546e89b9c6aa8b3411af7f648e9c0b2bb56ba50aac4df` |
| `gguf/neutrino-8b-fv5.gguf` | 4.093.015.136 | `1c13a34360b2531d28821fb6aee41708f99a040215a2522af37213c6c8c87211` |

## Arquitectura y entrenamiento
Neutrino-8B parte de Qwen/Qwen3-8B y lo empaqueta en el formato `trtc_v4`. El tipo de arquitectura lo registra el paquete `fermion-research` en tiempo de importaci\u00f3n (`import fermion`), por lo que `AutoModelForCausalLM` no puede leer el `config.json` del repositorio sin esa importaci\u00f3n previa; `trust_remote_code=True` no sirve como alternativa porque el repositorio no incluye `auto_map`. Es necesario `fermion-research` 0.2.12 o superior (en 0.2.11 hay que invocar `fermion.language_model_loader()` tras el import).

No hay informaci\u00f3n disponible sobre el n\u00famero de tokens de entrenamiento, la composici\u00f3n del dataset ni sobre si se aplicaron RLHF o DPO. S\u00ed se indica que es un modelo no-thinking, que se eval\u00faa con las etiquetas think desactivadas (`enable_thinking=False`) y que `generation_config.json` fija decodificaci\u00f3n greedy sin penalizaci\u00f3n de repetici\u00f3n ni top-k, de manera que `generate()`, `lm-eval` y `fermion generate` reproducen los mismos n\u00fameros publicados. El binario nativo de Linux x86-64 admite el flag `--exact` para igualar token a token la referencia PyTorch en `dtype=torch.float32` con decodificaci\u00f3n greedy; por defecto, los binarios nativos priorizan velocidad sobre coincidencia exacta.

## Capacidades
- Generaci\u00f3n de texto conversacional en modo chat, con plantilla de chat basada en el tokenizador de Qwen3-8B.
- Contexto largo de hasta 40.960 tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Tool calling y salida estructurada: la model card incluye ajustes recomendados espec\u00edficos para tool calling y structured output.
- Modo no-thinking: el modelo funciona con las etiquetas think desactivadas; no se documenta un modo de razonamiento extendido activable.
- Razonamiento matem\u00e1tico evaluado mediante GSM8K (resultados reportados por el autor, v\u00e9ase la secci\u00f3n de benchmarks).
- Seguimiento de instrucciones evaluado con IFEval.
- Uso de herramientas y funciones evaluado con BFCL (Berkeley Function Calling Leaderboard).
- Despliegue multiplataforma: CPU (macOS arm64, Linux x86-64), Apple silicon con MLX, GPU NVIDIA y Metal mediante llama.cpp.
- Capacidades multiling\u00fces: no disponibles en la informaci\u00f3n proporcionada; dependen del tokenizador y del modelo base Qwen3-8B.

## Casos de uso
- Atenci\u00f3n al cliente automatizada en CPU: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto y se ejecuta con pico de memoria residente inferior a 8 GiB en la ruta CPU, lo que permite desplegarlo en servidores sin GPU dedicada.
- Asistente conversacional local en equipos de desarrollador: con `pip install "fermion-research[torch]"` y una sola descarga de 3,9 GB, se obtiene un chat funcional en macOS arm64 y Linux x86-64 sin configurar CUDA ni cuantizar manualmente.
- Tool calling y funciones en agentes: la model card documenta ajustes recomendados para tool calling y structured output (temperatura cercana a cero, `top-p` 1.0, penalizaci\u00f3n de repetici\u00f3n 1.05 con ventana de 256 tokens, `max_new_tokens` 512, EOS 151645), y publica resultados en BFCL; encaja en pipelines que necesitan emitir llamadas a funciones de forma fiable.
- Inferencia en Apple silicon: el paquete MLX incluido en `mlx/` permite ejecutar el contenedor con Python sobre silicio de Apple, \u00fatil para prototipado y demos en port\u00e1tiles Mac.
- Integraci\u00f3n en herramientas llama.cpp: el GGUF `gguf/neutrino-8b-fv5.gguf` (4,09 GB) se ejecuta con llama.cpp en CPU, CUDA y Metal, lo que facilita encajarlo en stack existente de inferencia local junto con otros modelos GGUF.
- Evaluaci\u00f3n reproducible en investigaci\u00f3n: al fijar `generation_config.json` en greedy y ofrecer el flag `--exact`, el mismo punto de control permite comparar resultados entre la referencia PyTorch y los binarios nativos, algo \u00fatil para medir el efecto de la cuantizaci\u00f3n o del runtime.
- Resumen y an\u00e1lisis de documentos extensos: con 40.960 tokens de ventana y decodificaci\u00f3n greedy, el modelo puede procesar contratos, informes t\u00e9cnicos o transcripciones largas en una sola pasada sin trocear el contexto.
- Generaci\u00f3n de c\u00f3digo asistida en modo chat: el modelo no-thinking responde con latencias bajas y se integra en el flujo `fermion chat` o en `transformers` para sugerencias de c\u00f3digo y explicaci\u00f3n de fragmentos, siempre que el entorno acepte la licencia Apache 2.0.

## Benchmarks y rendimiento
La model card menciona que los ajustes de `generation_config.json` son los utilizados para publicar resultados en GSM8K, IFEval y BFCL, pero no incluye las cifras concretas en la informaci\u00f3n disponible.

| Benchmark | Neutrino-8B | Qwen3-8B (base) |
|---|---|---|
| GSM8K | No disponible en la informaci\u00f3n proporcionada | No disponible en la informaci\u00f3n proporcionada |
| IFEval | No disponible en la informaci\u00f3n proporcionada | No disponible en la informaci\u00f3n proporcionada |
| BFCL | No disponible en la informaci\u00f3n proporcionada | No disponible en la informaci\u00f3n proporcionada |

No se han publicado resultados de benchmarks con valores num\u00e9ricos en la informaci\u00f3n disponible.

## Requisitos de hardware
- Memoria: la ruta CPU alcanza un pico inferior a 8 GiB de memoria residente durante la carga y la conversaci\u00f3n.
- Almacenamiento: 3,9 GB para el contenedor principal, 2,56 GB para el transporte `.tv4z` (que se decodifica byte a byte al contenedor), 4,09 GB para el GGUF; el repositorio completo ocupa 10,6 GB.
- GPU recomendadas: no se especifican modelos concretos en la informaci\u00f3n disponible. La ruta GGUF es compatible con CUDA y Metal, por lo que es aplicable a GPU NVIDIA con soporte CUDA y a Apple silicon v\u00eda Metal; con ~4 GB de pesos, cabe en GPU consumer de 8 GB o m\u00e1s, aunque el autor no publica una tabla de VRAM por GPU.
- CPU: binarios nativos precompilados para macOS arm64 y Linux x86-64.
- Opciones de despliegue: motor pip `fermion-research[torch]` (ruta de referencia en PyTorch), binarios nativos en `bin/`, paquete MLX en `mlx/`, paquete GGUF en `gguf/` para llama.cpp (CPU, CUDA, Metal) y carga directa con `transformers` previa importaci\u00f3n de `fermion`.
- Latencia y throughput: no disponibles; el autor solo indica cualitativamente que los binarios nativos son la ruta r\u00e1pida frente a la referencia PyTorch.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|
| Neutrino-8B | 8.190.735.360 | 40.960 | Apache 2.0 | Contenedor `trtc_v4` + GGUF + MLX | No-thinking; requiere `import fermion` |
| Qwen/Qwen3-8B | 8B (valor exacto no disponible) | No disponible | Apache 2.0 (seg\u00fan el modelo base declarado) | Safetensors (seg\u00fan el modelo base declarado) | Modelo base de Neutrino-8B; soporta modo thinking |
| Alternativas de 8B de la misma categor\u00eda | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes en la informaci\u00f3n proporcionada |

No disponible: no se han facilitado datos de otros modelos comparables (Llama 3 8B, Mistral 7B, Gemma 2 9B u otros) ni del Qwen3-8B base m\u00e1s all\u00e1 de su identificador y su papel como modelo origen.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos en la informaci\u00f3n disponible; al derivar de Qwen3-8B, hereda los del modelo base, que tampoco se detallan.
- Alucinaci\u00f3n: no se aportan tasas ni evaluaciones de fidelidad; el modelo usa decodificaci\u00f3n greedy por defecto, lo que reduce la diversidad y puede aumentar la repetici\u00f3n si no se ajusta la penalizaci\u00f3n.
- Modo no-thinking: el modelo se distribuye y eval\u00faa con las etiquetas think desactivadas; no hay datos de comportamiento con razonamiento extendido activado, por lo que no debe asumirse paridad con Qwen3-8B en modo thinking.
- Carga con `transformers`: es obligatorio `import fermion` antes de `AutoTokenizer`/`AutoModelForCausalLM`; en caso contrario se obtiene un `ValueError` por tipo de modelo `trtc_v4` no reconocido. `trust_remote_code=True` no lo resuelve. Se necesita `fermion-research` 0.2.12 o superior, y `return_dict=True` en `apply_chat_template` con transformers 4.56 o superior.
- Descarga local obligatoria para la ruta `transformers`: el loader resuelve el contenedor respecto a una ruta local, por lo que hay que descargar el repositorio antes con `hf download`.
- Coincidencia de salida: los binarios nativos no producen salida id\u00e9ntica a la referencia salvo con `--exact` en el binario de Linux x86-64 y decodificaci\u00f3n greedy; en otros casos la salida es cercana pero no id\u00e9ntica token a token.
- Idiomas: el Hub no declara idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producci\u00f3n.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los t\u00e9rminos del modelo base Qwen3-8B y de los binarios nativos incluidos, cuyos t\u00e9rminos no se detallan en la informaci\u00f3n disponible.
- Dependencia de ecosistema: el formato `trtc_v4` solo es utilizable con el paquete `fermion-research` o con los artefactos GGUF/MLX alternativos; no hay `auto_map` en el repositorio.
- GGUF: el paquete `gguf/neutrino-8b-fv5.gguf` requiere una build concreta de llama.cpp descrita en `gguf/README.md`; una build est\u00e1ndar puede no funcionar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Neutrino-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paquete pip y c\u00f3digo de runtime: `pip install "fermion-research[torch]"` (repositorio no enlazado en la informaci\u00f3n disponible)
- Documentaci\u00f3n de GGUF: `gguf/README.md` dentro del repositorio del modelo
- Documentaci\u00f3n de MLX: `mlx/README.md` dentro del repositorio del modelo
- Manifiesto de ficheros: `MANIFEST.json` dentro del repositorio del modelo
- Papers, blogs y demos adicionales: no disponibles en la informaci\u00f3n proporcionada
