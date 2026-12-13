# Animateus/gemma-3-1b-pt-de-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-de-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario independiente Animateus. No es una release oficial de Google: se trata de una derivación con el vocabulario recortado a los tokens que realmente se usan en alemán e inglés americano, pensada para las sugerencias de texto en dispositivo de la aplicación TypeSeer. El modelo conserva la arquitectura y los pesos originales de Gemma 3 1B; solo se eliminan filas de la matriz de embeddings y las entradas correspondientes del tokenizador.

La motivación es puramente de eficiencia: en un modelo de 1B parámetros, aproximadamente un tercio del peso corresponde a la tabla de embeddings (262.144 tokens). Al quedarse con 95.024 tokens, el fichero pasa de 1,01 GB a 0,80 GB en Q6_K, con una reducción notable de memoria y latencia en CPU. El modelo está pensado para autocompletado de texto local, no para instrucciones conversacionales.

Es relevante para desarrolladores que necesiten un modelo de continuación de texto pequeño, multilingüe limitado (alemán e inglés), ejecutable en hardware modesto mediante llama.cpp, y que acepten el compromiso de perder calidad en idiomas fuera del vocabulario recortado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), derivado de `google/gemma-3-1b-pt` |
| Parametros totales | 807.363.712 (según safetensors del checkpoint base); tras el recorte de vocabulario, ligeramente inferior |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el checkpoint base Gemma 3 1B soporta contexto largo, pero no se confirma aquí) |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Alemán e inglés americano (vocabulario recortado); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 0,80 GB (Q6_K) |
| Tokens de vocabulario | 95.024 (frente a 262.144 del original) |
| SHA-256 | `2dd58dd4a2c88585eef99ea6d396bf18ccd39831a1ec2dcf8cbdaf937bd36c6b` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, en su variante de 1B parámetros, tomado como checkpoint base (preentrenado, sin ajuste por instrucciones). No se ha reentrenado: el autor convierte el checkpoint original a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta la matriz `token_embd` y el tokenizador, y cuantiza a Q6_K usando la misma importance matrix que la versión completa de Animateus.

El recorte de vocabulario se hizo con scripts propios de TypeSeer. Se conservan todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas y merges correspondientes del tokenizador; los ids de token se renumeran y los ids especiales se remapean. Las capas y el resto de pesos quedan intactos.

No se documentan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset original ni procesos de RLHF/DPO del checkpoint base. La innovación técnica destacable es el recorte de vocabulario guiado por frecuencia, que reduce el tamaño del fichero y el coste de inferencia a cambio de degradar idiomas no cubiertos.

## Capacidades

- Generación y continuación de texto en alemán e inglés americano, en modo base (sin formato de chat).
- Autocompletado y sugerencias de texto en dispositivo, que es el caso de uso para el que se creó.
- Tokenización eficiente para alemán e inglés: el 100 % de las líneas de prueba en alemán y el 97,6 % en inglés se dividen en exactamente los mismos tokens que con el modelo completo.
- Manejo degradado pero funcional de otros idiomas: las palabras fuera del vocabulario se escriben con tokens más cortos o bytes.
- No es un modelo de instrucciones: no soporta de forma fiable tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking) en la información disponible.
- Capacidades multilingües limitadas al vocabulario recortado; el rendimiento cae de forma acusada fuera de alemán e inglés.

## Casos de uso

- Autocompletado de texto en dispositivo: el modelo está diseñado para continuar texto en tiempo real con un consumo de memoria bajo (256 MB de pico para 120 pulsaciones), lo que lo hace apto para aplicaciones de escritorio o móviles sin conexión.
- Sugerencias predictivas en teclados y editores: el recorte de vocabulario a alemán e inglés reduce la latencia (1,0 s frente a 1,3 s para 120 pulsaciones) y el uso de CPU (0,3 s frente a 0,6 s), lo que encaja en interfaces interactivas.
- Procesamiento de texto local en aplicaciones de productividad: al ejecutarse con llama.cpp, puede integrarse en herramientas de escritorio para completar frases, redactar borradores o expandir abreviaturas sin enviar datos a la nube.
- Filtrado y generación de texto en pipelines ligeros: para tareas de continuación de bajo coste en servidores con poca memoria, el fichero de 0,80 GB cabe en entornos con recursos limitados.
- Prototipado de aplicaciones de lenguaje en alemán e inglés: sirve como modelo base pequeño para experimentar con generación de texto antes de escalar a modelos mayores.
- Evaluación de técnicas de recorte de vocabulario: el modelo y sus mediciones publicadas (mismos tokens, misma sugerencia, caracteres ahorrados) son un caso de estudio para quien quiera replicar la técnica en otros idiomas.

## Benchmarks y rendimiento

El autor publica mediciones propias de su test de continuación de texto de TypeSeer (longitud media, temperatura 0), comparando el modelo completo `Animateus/gemma-3-1b-pt-GGUF` con esta versión recortada:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| de | sí | 100,0 % | 91,3 % | 1,82 → 1,82 | 50,4 % → 50,6 % |
| en | sí | 97,6 % | 78,0 % | 2,26 → 2,26 | 55,3 % → 55,3 % |
| pl | no | 0,0 % | 14,1 % | 1,27 → 0,36 | 35,9 % → 12,0 % |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 1,3 s, 0,6 s de CPU, 335 MB de pico; modelo recortado 1,0 s, 0,3 s de CPU, 256 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 0,80 GB; en inferencia con llama.cpp el pico medido es de 256 MB en el test de continuación de 120 pulsaciones.
- GPU recomendadas: no se especifican; por tamaño, cabe en cualquier GPU consumer con al menos 2 GB de memoria libre (GTX 1050, RTX 3050, RTX 4060, etc.), así como en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por compatibilidad GGUF también Ollama, llama-cpp-python y otros runners basados en llama.cpp. No se documenta soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: 1,0 s para 120 pulsaciones en el hardware de prueba del autor, con 0,3 s de CPU y 256 MB de pico. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-de-en-GGUF | ~807 M (recortado) | no disponible | 95.024 tokens | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | ~807 M | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | ~807 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors |

La comparativa se limita a las variantes del mismo checkpoint base, que es la información disponible. No se dispone de datos de benchmarks estándar para comparar con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones complejas.
- El recorte de vocabulario degrada de forma severa idiomas distintos del alemán e inglés: en polaco, la primera palabra correcta cae del 35,9 % al 12,0 % y los caracteres ahorrados de 1,27 a 0,36.
- Riesgo de alucinación inherente a un modelo base de 1B parámetros; no se han publicado evaluaciones de fidelidad.
- No se documentan sesgos conocidos en la información disponible, aunque al derivar de un modelo entrenado con web (FineWeb y FineWeb-2) es probable que herede sesgos de esos corpus.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2); es obligatorio revisar `LICENSE`, `PROHIBITED_USE_POLICY.md` y `NOTICE` antes de uso comercial.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- La longitud de contexto no se documenta en la información disponible; conviene verificar el límite real del checkpoint base antes de usarlo con entradas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-de-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión completa GGUF de Animateus: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
