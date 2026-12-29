# datarum/MinervaE-20B-A3B-Instruct-GGUF

## Resumen

MinervaE-20B-A3B-Instruct-GGUF es una conversión no oficial a formato GGUF del modelo sapienzanlp/MinervaE-20B-A3B-Instruct, desarrollado por Sapienza NLP y convertido por DATARUM ALGORITHMICA para su uso en llama.cpp. El modelo original tiene 20.494.138.944 parámetros totales y una nomenclatura A3B que indica arquitectura MoE con aproximadamente 3.000 millones de parámetros activos, orientada a italiano e inglés.

El problema que resuelve esta conversión es la incompatibilidad del tokenizador de MinervaE con llama.cpp (release b13731): el modelo aplica una regla propia de pre-tokenización para elisiones italianas (dell', nell', all', un', quest', po', con comillas simples y tipográficas) que llama.cpp no reconoce, provocando el error "BPE pre-tokenizer was not recognized" en el conversor. El autor aporta un parche (`llama_minervae.patch`) que añade un nuevo tipo de pre-tokenizador, `minervae`, mediante el motor de expresiones regulares propio de llama.cpp.

La relevancia actual radica en que permite ejecutar localmente un MoE de 20B en italiano e inglés con licencia Apache-2.0, aunque solo se ofrece la cuantización Q8_0 (21,8 GB) y requiere compilar llama.cpp con el parche. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (indicada por la nomenclatura A3B; detalles de la arquitectura base no disponibles) |
| Parámetros totales | 20.494.138.944 |
| Parámetros activos | aproximadamente 3.000 millones (según nomenclatura A3B; dato no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (8 bits; tensores pequeños mantenidos en F32) |
| Idiomas soportados | it, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base. La nomenclatura "20B-A3B" indica un modelo de mezcla de expertos (MoE) con 20.494.138.944 parámetros totales y aproximadamente 3.000 millones activos por token. El tokenizador es específico de MinervaE: antes de tokenizar mantiene intactas las elisiones italianas (dell', nell', all', un', quest', po' y otras, con ' y ’), regla que el autor del parche ha trasladado a llama.cpp como pre-tokenizador `minervae` mediante el motor de regex de llama.cpp, sin implementar un divisor a mano, y registrando la huella ("fingerprint") del tokenizador en el conversor.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF, DPO o instrucción. La model card de la conversión no documenta detalles técnicos de innovación propios del modelo base. Como verificación, el autor indica que 6.226 textos en italiano e inglés (preguntas y respuestas de benchmark, más casos difíciles con elisiones, mayúsculas, números y espaciado) fueron tokenizados con llama.cpp parcheado y con el `tokenizer.json` original de MinervaE, con identificadores idénticos en los 6.226 casos, y que el test `test-unicode` de llama.cpp pasa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline "conversational", plantilla de chat ChatML con etiquetas `im_start` e `im_end`, activable con `--jinja`).
- Instrucciones en italiano e inglés.
- Pre-tokenización fiel al tokenizador original: manejo correcto de elisiones italianas, mayúsculas, números y espaciado.
- Ejecución local en llama.cpp, tanto en CPU como con aceleración CUDA (compilable con `-DGGML_CUDA=ON`).
- Compatibilidad con endpoints (tag "endpoints_compatible" del Hub).
- No se informa de capacidades de visión, audio, tool calling, function calling, modo de razonamiento explícito ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional en italiano: el modelo está especializado en italiano y soporta conversaciones multi-turno mediante la plantilla ChatML incluida en el GGUF, lo que permite desplegarlo en aplicaciones de atención al cliente y chatbots para hispanohablantes o italianos que requieran procesar texto con elisiones y formas italianas correctamente tokenizadas.
- Generación y edición de texto en italiano: redacción de correos, resúmenes y documentos en italiano, donde la pre-tokenización fiel al tokenizador original evita degradar la calidad de las respuestas en texto con elisiones.
- Despliegue local en hardware propio: mediante llama-server, con unos 22 GB de memoria GPU o RAM más espacio para el contexto, encaja en GPUs profesionales de 24 GB o superiores y en servidores con CPU de muchos núcleos, útil para entornos con requisitos de privacidad.
- Traducción italiano-inglés: dado el soporte bilingüe declarado, sirve para tareas de traducción y reescritura entre ambos idiomas en aplicaciones de documentación técnica.
- Evaluación de modelos MoE en producción: la combinación de 20B totales y ~3B activos permite probar la viabilidad de inferencia de un MoE de gran tamaño con un coste de cómputo por token acotado en llama.cpp.
- Prototipado de agentes conversacionales bilingües: con licencia Apache-2.0, se puede integrar en pipelines internos de desarrollo sin restricciones de uso comercial, siempre que se aplique el parche de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 22 GB para la cuantización Q8_0 (21,8 GB de pesos, tensores pequeños en F32), más espacio adicional para el contexto.
- GPU recomendadas: motivo de memoria 24 GB o superior (por ejemplo, RTX 4090 o GPUs profesionales de 24 GB o más); no se especifican modelos concretos en la información disponible.
- GPU de consumo: cabe en GPUs de 24 GB como la RTX 4090 en solitario; no cabe en GPUs de 16 GB o menos con esta cuantización.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con el parche `llama_minervae.patch` aplicado sobre la release b13731; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MinervaE-20B-A3B-Instruct-GGUF (esta conversión) | 20,49B totales, ~3B activos | no disponible | Apache-2.0 | GGUF Q8_0 | Requiere parche de llama.cpp b13731; solo Q8_0 |
| sapienzanlp/MinervaE-20B-A3B-Instruct | 20,49B totales, ~3B activos | no disponible | Apache-2.0 | original (pesos completos) | Modelo base oficial; no cuantizado a GGUF |
| Minerva-7B (referencia citada en la model card) | 7B (aproximado) | no disponible | no disponible | GGUF compatible con llama.cpp sin parche | Tokenización diferente en italiano según el autor |

No hay más alternativas comparables en la información disponible; no se han publicado resultados de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Solo se ofrece la versión de 8 bits (Q8_0); las puntuaciones de este fichero no se han comparado todavía con las del modelo a precisión completa.
- Requiere compilar llama.cpp con el parche `llama_minervae.patch`; sin él, llama.cpp rechaza el archivo porque no reconoce el pre-tokenizador `minervae`.
- Probado solo en llama.cpp b13731; las versiones posteriores pueden requerir adaptar el parche.
- El parche no ha sido aceptado en llama.cpp, por lo que hasta ese momento es imprescindible usar una compilación parcheada.
- Disponible únicamente para italiano e inglés (it, en); no se indica soporte de otros idiomas.
- Licencia Apache-2.0 (permite uso comercial), heredada del modelo base. No se documentan sesgos ni riesgos de alucinación en la información disponible.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones muy largas.
- Conversión no oficial: no es un lanzamiento de Sapienza NLP; los pesos y el entrenamiento son del autor original, la conversión y el parche son de DATARUM ALGORITHMICA.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/datarum/MinervaE-20B-A3B-Instruct-GGUF
- Modelo base: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Organización Sapienza NLP en Hugging Face: https://huggingface.co/sapienzanlp
