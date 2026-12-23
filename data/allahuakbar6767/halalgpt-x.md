# allahuakbar6767/HalalGPT-X

## Resumen

HalalGPT-X es una coleccion de modelos de lenguaje ultrapequenos de caracter educativo publicados por el usuario allahuakbar6767 bajo la marca HalalAI. No son modelos de proposito general: se trata de juguetes tecnicos de entre 100 y 26.629 parametros, entrenados a nivel de caracter sobre textos breves en ruso y arabe relacionados con terminologia islamica (Allah, halal, La Meca, la Kaaba, frases arabes habituales). El objetivo declarado es experimentar con el formato GGUF, la tokenizacion a nivel de caracter y la inferencia minima en `llama.cpp`, no mantener conversaciones ni razonar.

El modelo principal, `halal_gpt_x_v2_llama.gguf`, es un transformer tipo Llama de 2 capas con `d=32`, 2 cabezas de atencion, `head_dim=16`, `f=64` y pesos atados (tied embeddings), con 26.048 parametros y un vocabulario de 169 tokens. El repositorio incluye tambien variantes de 756 y 100 parametros, y un modelo heredado con arquitectura propia `halalgptx` (MLP de Bengio) que solo funciona con un runner personalizado. La relevancia es puramente didactica: sirve para inspeccionar como se construye y ejecuta un GGUF v3 minimo en `llama.cpp` u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (variante principal `halal_gpt_x_v2_llama.gguf`: 2 capas, `d=32`, `h=2`, `head_dim=16`, `f=64`, pesos atados). Existe una variante heredada `halalgptx` (MLP de Bengio, `C=12`, `H=24`) |
| Parametros totales | 26.048 (`v2_llama`), 756 (`llama_ru`), 100 (`llama_100p`), 26.629 (`v2`, arquitectura `halalgptx`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; los ejemplos de uso fijan `-c 160` para `v2_llama` y `-c 32` para las variantes pequenas |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `F32` con alineacion de 32 bytes |
| Idiomas soportados | Ruso, arabe e ingles (ru, ar, en); el vocabulario cubre alfabeto ruso completo, 24 letras arabes y 52 letras latinas |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`F32`, 32-byte aligned) |

## Arquitectura y entrenamiento

El modelo principal es un transformer decoder-only de estilo Llama con solo 2 capas, dimension `d=32`, 2 cabezas de atencion de dimension 16, capa feed-forward de `f=64` y embeddings atados. La tokenizacion es a nivel de caracter mediante SentencePiece con `tokenizer.ggml.model = "llama"` y `add_space_prefix = false`; el vocabulario de 169 tokens incluye las 66 letras rusas (`А–Я`, `Ё`, `а–я`, `ё`), 24 letras arabes, 52 letras latinas, digitos, puntuacion y `<0x0A>`. Las variantes mas pequenas reducen capas, dimension y vocabulario hasta llegar a 100 parametros exactos con 36 tokens.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. La unica descripcion disponible indica que se entreno sobre textos cortos en ruso y arabe acerca de HalalGPT-X, HalalAI, Allah y Sus nombres, el profeta Muhammad, Aisha, La Meca, la Kaaba, el islam, lo halal y frases arabes como `الله أكبر`, `بسم الله`, `ما شاء الله` o `الحمد لله`. No se documenta ninguna innovacion tecnica destacable (ni decodificacion especulativa, ni atencion lineal, ni modos de razonamiento).

## Capacidades

- Generacion de texto a nivel de caracter en ruso, arabe y latin, limitada a continuaciones muy cortas y a dominios muy acotados (terminologia islamica y frases arabes habituales).
- No dispone de razonamiento, matematicas, generacion de codigo ni vision.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue nominal (ru, ar, en) restringida al alfabeto y a los textos de entrenamiento; no es un modelo multilingue funcional en sentido amplio.
- No dispone de modo de pensamiento ni de etiquetas think; el autor no menciona ninguna capacidad especial de este tipo.
- Inferencia compatible con `llama.cpp` (`llama-cli`, `llama-completion`, `llama-server`) y con Ollama mediante un `Modelfile`; la variante `halalgptx` requiere un runner propio.

## Casos de uso

- Aprendizaje del formato GGUF v3: el modelo permite abrir un archivo GGUF minimo en un editor hexadecimal o con herramientas como `gguf-dump` y estudiar la cabecera, la tabla de tensores y la alineacion de 32 bytes sin la complejidad de un modelo grande.
- Practica de tokenizacion a nivel de caracter: con 169 tokens y SentencePiece en modo `llama` (`add_space_prefix = false`), sirve para entender como se construye un vocabulario multi-escritura y como afecta al pipeline de inferencia de `llama.cpp`.
- Pruebas de integracion de `llama.cpp` y Ollama en entornos de desarrollo: al pesar entre 3 KB y 107 KB y caber holgadamente en CPU, permite validar scripts, `Modelfile`, endpoints HTTP de `llama-server` y flujos de CI sin consumir GPU ni memoria.
- Experimentos docentes sobre escalado de parametros: la coleccion ofrece cuatro puntos (100, 756, 26.048 y 26.629 parametros) para comparar el comportamiento de un transformer frente a un MLP de Bengio en tareas de continuacion de texto.
- Demostracion de inferencia determinista: con `--temp 0` y ventanas de 160 tokens, el modelo produce continuaciones reproducibles utiles para ilustrar el efecto de la temperatura y del muestreo en `llama.cpp`.
- Pruebas de compatibilidad de cuantizacion y backend: al ser modelos F32 diminutos, se pueden usar como caso base para validar conversiones, `-ngl 0`, `-fa off` y otras opciones de `llama.cpp` antes de pasar a modelos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. Los archivos ocupan entre 3,06 KB (`halal_gpt_x_llama_100p.gguf`) y 107,1 KB (`halal_gpt_x_v2_llama.gguf`); la inferencia puede ejecutarse integramente en CPU con `-ngl 0`.
- GPU recomendadas: no aplica; no se requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, incluida cualquier iGPU o incluso en un microcontrolador con suficiente RAM; no se documentan requisitos especificos.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-completion`, `llama-server`) y Ollama (`ollama create` / `ollama run`). La variante `halal_gpt_x_v2.gguf` con arquitectura `halalgptx` solo funciona con un runner personalizado.
- Latencia y throughput estimados: no disponibles; por el tamano (26.048 parametros como maximo) la generacion es del orden de miles de tokens por segundo en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HalalGPT-X (`v2_llama`) | 26.048 | No disponible (ejemplos con `-c 160`) | MIT | GGUF en Hugging Face |
| HalalGPT-X (`llama_ru`) | 756 | No disponible (ejemplos con `-c 32`) | MIT | GGUF en Hugging Face |
| HalalGPT-X (`llama_100p`) | 100 | No disponible (ejemplos con `-c 32`) | MIT | GGUF en Hugging Face |
| HalalGPT-X (`v2`, `halalgptx`) | 26.629 | No disponible | MIT | GGUF en Hugging Face (runner propio) |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria y autores independientes en la informacion proporcionada; las unicas alternativas documentadas son las propias variantes del mismo repositorio.

## Limitaciones y advertencias

- Los modelos tienen entre 100 y 26.629 parametros: no son aptos para conversacion general, razonamiento, codigo ni matematicas. El propio autor lo indica explicitamente en la model card.
- El entrenamiento se limita a textos muy cortos en ruso y arabe sobre terminologia islamica; no hay datos sobre sesgos, pero el dominio tan estrecho implica que cualquier prompt fuera de ese ambito producira salidas sin sentido.
- Riesgo de alucinacion: practicamente total fuera del dominio de entrenamiento; incluso dentro de el, las continuaciones son a nivel de caracter y no forman frases coherentes.
- El alcance del recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La variante `halal_gpt_x_v2.gguf` (arquitectura `halalgptx`) no es compatible con `llama.cpp` ni con Ollama; requiere un runner personalizado.
- La licencia MIT permite uso comercial, pero el modelo no es funcional para aplicaciones en produccion; cualquier uso real requeriria un modelo de proposito general.
- No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineacion, lo que impide evaluar su procedencia y reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la fecha de creacion indicada es 2026-12-22, lo que sugiere un proyecto reciente sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/allahuakbar6767/HalalGPT-X
