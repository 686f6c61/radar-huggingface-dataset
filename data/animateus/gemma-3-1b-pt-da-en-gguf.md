# Animateus/gemma-3-1b-pt-da-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-da-en-GGUF` es una conversión a formato GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo entrenado desde cero, sino de una derivación del modelo original con una modificación sustancial: el vocabulario ha sido recortado de 262.144 tokens a 94.194, conservando únicamente los tokens utilizados por el danés y el inglés estadounidense. El objetivo es reducir el tamaño del archivo y acelerar la inferencia en dispositivos locales, concretamente para el motor de sugerencias de texto TypeSeer.

El modelo conserva la arquitectura, las capas y los pesos originales de Gemma 3 1B; solo se han eliminado filas de la matriz de embeddings `token_embd` y las entradas correspondientes del tokenizador, con renumeración de los identificadores de token. El resultado es un archivo de 0,80 GB en cuantización Q6_K (frente a 1,01 GB del GGUF completo de referencia), con un rendimiento prácticamente idéntico en danés e inglés y un deterioro notable en otros idiomas.

Es relevante para desarrolladores que necesiten un modelo de lenguaje pequeño, ejecutable en CPU, para autocompletado o continuación de texto en danés e inglés, con un consumo de memoria reducido. Al ser un checkpoint base (no ajustado por instrucciones), no está pensado para diálogo con formato de chat, sino para continuación de texto sin formato.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) |
| Parámetros totales | 806.407.552 (tras recorte de vocabulario) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Danés e inglés estadounidense (vocabulario recortado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el checkpoint base original. Lo que sí se documenta es el proceso de derivación: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte del vocabulario y cuantización a Q6_K con la misma matriz de importancia (imatrix) que el GGUF completo de referencia.

El recorte del vocabulario es la innovación principal. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y las entradas correspondientes del tokenizador, con renumeración de IDs y remapeo de tokens especiales. Las capas y los pesos restantes no se modificaron.

## Capacidades

- Generación y continuación de texto sin formato (checkpoint base, no ajustado por instrucciones).
- Predicción de siguiente token optimizada para danés e inglés estadounidense.
- Sugerencia de texto y autocompletado en tiempo real en dispositivos locales.
- Ejecución en CPU mediante llama.cpp, con bajo consumo de memoria.
- Soporte de otros idiomas de forma degradada: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, lo que empeora la predicción.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Autocompletado de texto en danés e inglés en aplicaciones de escritorio o móviles: el modelo está diseñado específicamente para el motor TypeSeer, con tiempos de 1,2 s y 258 MB de pico de memoria para 120 pulsaciones en CPU, lo que lo hace adecuado para sugerencias en tiempo real.
- Predicción de siguiente palabra en editores de texto: la alta coincidencia de tokens (100% en danés, 97,6% en inglés) y la tasa de acierto de primera palabra (40,4% en danés, 55,2% en inglés) permiten sugerencias rápidas y razonables.
- Teclados predictivos para dispositivos de bajos recursos: el tamaño de 0,80 GB y la ejecución en CPU sin GPU permiten integrarlo en entornos con memoria limitada.
- Generación de texto de relleno o borradores en danés e inglés: al ser un modelo base, puede continuar un fragmento de texto con coherencia local, útil para prototipos y pruebas.
- Filtrado o clasificación ligera de texto mediante perplejidad: el modelo puede puntuar la probabilidad de secuencias en danés e inglés para tareas de detección de anomalías o validación.
- Investigación sobre recorte de vocabulario y eficiencia de tokenizadores: el repositorio documenta métricas comparativas (tokens idénticos, caracteres ahorrados, acierto de primera palabra) que sirven como referencia para experimentos similares.
- Despliegue en entornos sin GPU para demostraciones de modelos Gemma: permite probar la familia Gemma 3 en CPU con llama.cpp sin descargar el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí proporciona mediciones propias de su test de continuación de texto (TypeSeer, longitud media, temperatura 0):

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| da | sí | 100,0% | 83,9% | 1,45 → 1,45 | 40,1% → 40,4% |
| en | sí | 97,6% | 76,3% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 13,8% | 1,27 → 0,36 | 35,9% → 11,9% |

Mediciones de rendimiento para 120 pulsaciones: versión completa 1,5 s, 0,7 s de CPU, 333 MB de pico; versión recortada 1,2 s, 0,4 s de CPU, 258 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q6_K ocupa 0,80 GB en disco y el pico de memoria medido en CPU es de 258 MB para la carga de trabajo documentada.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU compatible con llama.cpp puede ejecutarlo, pero no se documentan requisitos específicos.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada, gracias a su tamaño reducido.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por extensión cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp.
- Latencia y throughput: 1,2 s para 120 pulsaciones en CPU (0,4 s de CPU) según las mediciones del autor; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-da-en-GGUF | 806.407.552 | no disponible | da, en (recortado) | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | no disponible (modelo completo) | no disponible | multilingüe (vocabulario completo) | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | no disponible | no disponible | multilingüe | Gemma Terms of Use | safetensors |

La comparación directa con el GGUF completo de referencia muestra que el recorte reduce el tamaño de 1,01 GB a 0,80 GB y mejora ligeramente la latencia en danés e inglés, a costa de un deterioro severo en idiomas no contemplados (polaco: primera palabra correcta cae de 35,9% a 11,9%). No se dispone de datos de benchmarks estándar para comparar con otros modelos de 1B parámetros.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones; hay que alimentarlo con texto sin formato para continuación.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del danés y el inglés estadounidense; el propio autor lo documenta con el caso del polaco.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy de la sección 3.2; es necesario revisarlas antes de cualquier uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en un modelo base de 1B parámetros sin ajuste por instrucciones.
- No se documentan sesgos conocidos, longitud de contexto ni comportamiento multilingüe más allá de las mediciones del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La fecha de creación indicada (2026-12-12) es futura respecto a la información habitual; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-da-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
