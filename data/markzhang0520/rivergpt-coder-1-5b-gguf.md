# MarkZhang0520/RiverGPT-Coder-1.5B-GGUF

## Resumen

RiverGPT-Coder-1.5B-GGUF es una distribucion en formato GGUF del modelo RiverGPT-Coder-1.5B, un modelo especializado en completado de codigo C++ mediante la tecnica fill-in-the-middle (FIM), desarrollado por MarkZhang0520 para integrarse en el editor RideCPP. El modelo parte de Qwen2.5-Coder-1.5B (licencia Apache-2.0) como base y ha sido adaptado especificamente para la tarea de completar fragmentos de codigo entre un prefijo y un sufijo dados.

El repositorio contiene un unico archivo en cuantizacion f16 de 3.093.669.408 bytes, pensado para su uso con Ollama mediante un Modelfile incluido. El modelo tiene 1.543.714.304 parametros totales y espera prompts en formato FIM crudo con los tokens especiales de prefijo, sufijo y punto medio.

Se trata de un modelo muy nichado: no es un asistente conversacional general, sino una herramienta de autocompletado de codigo C++ para un editor concreto. La informacion publica disponible es escasa (sin licencia declarada en el repo, sin idiomas declarados, sin benchmarks), por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (unica publicada); Q4 planificada segun la model card |
| Idiomas soportados | no disponible (orientado a codigo C++) |
| Licencia | no disponible en el repo; el modelo base es Apache-2.0 |
| Formato de pesos | GGUF (f16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B, con 1.543.714.304 parametros. La adaptacion principal consiste en el entrenamiento para la tarea fill-in-the-middle, usando los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>` para delimitar el contexto. El modelo no esta pensado para generacion autoregresiva libre, sino para predecir el fragmento intermedio entre un prefijo y un sufijo de codigo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado especifico. La model card solo indica que es una build GGUF del modelo RiverGPT-Coder-1.5B y que esta orientado al editor RideCPP. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Completado de codigo C++ mediante fill-in-the-middle: recibe prefijo y sufijo y genera el fragmento intermedio.
- Integracion con el editor RideCPP como motor de autocompletado.
- Uso via Ollama con un Modelfile proporcionado por el autor.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- No se documentan capacidades de razonamiento general, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se documentan capacidades multilingues mas alla del codigo C++.
- No se documenta un modo de razonamiento explicito (thinking mode).

## Casos de uso

- Autocompletado en el editor RideCPP: el modelo se invoca con el prefijo y el sufijo del codigo en el cursor y devuelve el fragmento intermedio, integrandose directamente en el flujo de edicion del desarrollador.
- Relleno de funciones incompletas en C++: dado el inicio de una funcion y su cierre, el modelo puede sugerir el cuerpo completo, util en refactorizaciones guiadas.
- Generacion de bloques entre llaves en estructuras de control: al escribir la cabecera de un `if`, `for` o `while` y la llave de cierre, el modelo completa el cuerpo.
- Prototipado rapido en C++: para desarrolladores que trabajan en el ecosistema RideCPP, acelera la escritura de codigo repetitivo o boilerplate.
- Entornos locales sin conexion: al distribuirse como GGUF f16 y ejecutarse con Ollama, puede desplegarse en maquinas locales sin dependencia de APIs externas.
- Pruebas de integracion de FIM en pipelines propios: sirve como referencia para evaluar el formato de tokens FIM y el comportamiento de un modelo pequeno especializado en completado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en f16: aproximadamente 3 GB solo para pesos, mas overhead de contexto y KV cache; en la practica se recomienda al menos 4-6 GB de VRAM.
- La cuantizacion Q4 anunciada reduciria el peso a aproximadamente 0,8-1 GB, aunque no esta publicada.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) deberia poder ejecutar la version f16 con contexto moderado.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas.
- Opciones de despliegue: Ollama (soporte documentado con Modelfile), llama.cpp (formato GGUF), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| RiverGPT-Coder-1.5B-GGUF | 1,54 B | no disponible | FIM C++ (RideCPP) | no disponible (base Apache-2.0) | GGUF f16 |
| Qwen2.5-Coder-1.5B | 1,54 B | no disponible en esta ficha | Codigo general, FIM | Apache-2.0 | safetensors, GGUF |
| Modelos FIM pequenos de codigo (categoria general) | ~1-2 B | variable | Autocompletado | variable | variable |

El modelo base Qwen2.5-Coder-1.5B es la referencia natural: RiverGPT-Coder-1.5B es una adaptacion del mismo con especializacion en C++ y en el editor RideCPP. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; aunque el modelo base es Apache-2.0, la licencia efectiva de esta distribucion debe confirmarse con el autor antes de uso comercial.
- El modelo esta disenado exclusivamente para completado FIM de codigo C++; no es un asistente conversacional ni un modelo de proposito general.
- No se documentan idiomas soportados; se asume orientacion a codigo, no a lenguaje natural multilingue.
- No hay benchmarks publicados, por lo que el rendimiento real frente a alternativas es desconocido.
- Riesgo de alucinacion de APIs, funciones o librerias inexistentes en el codigo generado, comun en modelos de completado de codigo.
- Solo se publica cuantizacion f16; la cuantizacion Q4 esta anunciada pero no disponible, lo que limita el despliegue en hardware muy restringido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la mayoria de referencias, lo que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B
- Repositorio del editor RideCPP: https://github.com/JiangWanZhengChouYv/RiverGPT-Coder
