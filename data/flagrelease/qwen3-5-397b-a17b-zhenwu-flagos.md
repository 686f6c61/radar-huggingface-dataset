# FlagRelease/Qwen3.5-397B-A17B-zhenwu-FlagOS

## Resumen

Qwen3.5-397B-A17B-zhenwu-FlagOS es una variante de despliegue del modelo multimodal Qwen3.5-397B-A17B de Alibaba Cloud, adaptada por la comunidad Zhongzhi FlagOS para ejecutarse sobre aceleradores PPU-ZW810E de 16 tarjetas mediante la pila unificada FlagOS. El paquete que se distribuye en Hugging Face (FlagRelease/Qwen3.5-397B-A17B-zhenwu-FlagOS) contiene los pesos en formato safetensors con licencia Apache 2.0 y se acompaña de una imagen de contenedor vLLM-plugin-FL (69,1 GB) que permite levantar un servidor de inferencia listo para usar sin escribir kernels específicos para el chip.

El modelo base es un Mixture-of-Experts disperso de arquitectura híbrida que combina Gated Delta Networks con capas MoE, con 403.397.928.944 parámetros totales según los metadatos del Hub y, según el nombre del modelo, 17B parámetros activos por token. Alibaba publicó Qwen3.5 el 16 de febrero de 2026 con un entrenamiento multimodal de fusión temprana sobre tokens de visión y texto, y la variante Zhenwu reproduce el rendimiento del stack de referencia en GPUs NVIDIA sobre hardware PPU con TP8×PP2 (paralelismo de tensor de 8 y de pipeline de 2).

La relevancia actual es doble: por un lado Qwen3.5 se presenta como paridad o mejora frente a Qwen3-VL en razonamiento, código, agentes y comprensión visual; por otro, esta adaptación demuestra despliegue Day 0 sobre silicio alternativo a NVIDIA, con validaciones publicadas de Math_500 (98,00), MMLU (93,86) y multimodales (MMBench-en 92, MMStar 74,17, ERQA 67,33, AIME 93,33).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso híbrido con Gated Delta Networks y fusión multimodal temprana (tipo qwen3_5_moe) |
| Parametros totales | 403.397.928.944 |
| Parametros activos | 17B (indicado en el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | No disponible en la model card; la configuración de servicio publicada usa --max-model-len 65536 |
| Tipos de cuantizacion | No disponible; el despliegue publicado usa BF16 |
| Idiomas soportados | 201 idiomas y dialectos según el anuncio de Qwen3.5; las etiquetas del Hub declaran zh y en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 806,8 GB; inferencia en BF16) |

## Arquitectura y entrenamiento

Qwen3.5-397B-A17B emplea una arquitectura híbrida: capas de atención lineal basadas en Gated Delta Networks combinadas con capas de Mixture-of-Experts disperso. La model card atribuye a esta combinación un alto throughput de inferencia con baja latencia y menor sobrecoste de cómputo. El entrenamiento base parte de fusión temprana sobre tokens multimodales (texto e imagen) y, según el autor, alcanza paridad intergeneracional con Qwen3 y supera a Qwen3-VL en benchmarks de razonamiento, programación, agentes y comprensión visual. El modelo soporta además un modo de razonamiento identificado por el parser `--reasoning-parser qwen3` en la configuración de vLLM.

En cuanto al post-entrenamiento, la model card menciona generalización de RL escalable sobre entornos con millones de agentes y distribuciones de tareas de complejidad progresiva, así como una infraestructura de RL asíncrona y una eficiencia de entrenamiento multimodal cercana al 100 % respecto a entrenamiento solo de texto. No se publican en la información disponible el número de tokens de entrenamiento ni la composición del dataset. La variante zhenwu-FlagOS no modifica los pesos: es una adaptación de despliegue validada contra el stack nativo mediante FlagTree (0.7.0+ppu3.6), FlagGems (5.5.0.dev0), vLLM 0.32.0 y vllm-plugin-FL 0.5.0-dev, con BF16 y TP8×PP2 sobre 16 PPU-ZW810E de 96 GB.

## Capacidades

- Generación de texto y razonamiento multimodal de fusión temprana (visión y texto en un único modelo base).
- Programación y tareas de ingeniería de software, según la evaluación declarada frente a Qwen3-VL.
- Desempeño elevado en matemáticas (Math_500 98,00 y AIME 93,33 en la evaluación del stack FlagOS).
- Comprensión visual: MMBench-en 92, MMStar 74,17 y ERQA 67,33.
- Modo de razonamiento explícito, integrado en vLLM mediante `--reasoning-parser qwen3`.
- Soporte multilingüe ampliado: 201 idiomas y dialectos según el anuncio; las etiquetas del Hub solo acreditan chino e inglés.
- Capacidades de agente: entrenamiento con RL sobre entornos multiagente y tareas progresivamente complejas.
- Pila de despliegue integrada: scripts de inferencia preconfigurados e imagen Docker con vLLM y kernels FlagOS para PPU.

## Casos de uso

- Atención al cliente multilingüe: el modelo declara cobertura de 201 idiomas y dialectos, y la ventana de servicio publicada de 65.536 tokens permite mantener historiales largos de conversación con contexto visual (capturas, imágenes de productos).
- Análisis de documentos técnicos con imágenes: al combinar fusión temprana e imagen en el entrenamiento base, puede extraer información de manuales, planos o gráficos con una única pasada en lugar de encadenar un modelo de visión y otro de texto.
- Asistentes de programación asistida: los resultados declarados en razonamiento y código frente a Qwen3-VL lo sitúan como candidato para revisión de código, generación de tests y explicación de código heredado en un servidor vLLM propio.
- Agentes de varios pasos en entornos orquestados: el entrenamiento con RL sobre scaffolds masivos de agentes lo hace adecuado para flujos que requieren planificación y aplicación de herramientas (tool calling), aunque la model card no detalla el esquema específico de function calling.
- Resolución simbólica y matemática de alto nivel: con Math_500 al 98,00 y AIME al 93,33, es viable para asistencia en competiciones de matemáticas, verificación de demostraciones o tutoría avanzada.
- Evaluación y benchmarking en silicio no NVIDIA: el paquete FlagOS permite reproducir evaluaciones como MMLU o evaluación visual en PPU-ZW810E sin portar manualmente los kernels, lo que resulta útil a equipos de evaluación de hardware.
- Despliegue soberano con licencia permisiva: la licencia Apache 2.0 sobre pesos safetensors y el contenedor publicado reducen fricción legal y operativa para instituciones que deban ejecutar modelos en hardware local.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-397B-A17B-Nvidia-Origin | Qwen3.5-397B-A17B-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | no disponible | 98,00 |
| MMLU | no disponible | 93,86 (macro 93,95) |
| MMBench_en | 91,6 | 92 |
| MMStar | 73,33 | 74,17 |
| ERQA | no disponible | 67,33 |
| AIME | no disponible | 93,33 |

Nota de la model card: los valores de Math_500 y MMLU corresponden a una validación textual re-ejecutada el 23 de diciembre de 2026 con el stack `v0.32.0-thead-ci` y plugin-FL 0.5.0-dev; MMBench_en, MMStar, ERQA y AIME provienen del re-test de la imagen publicada el 9 de diciembre de 2026 y no se re-evaluaron en esa ronda.

## Requisitos de hardware

- Inferencia de referencia: 16 aceleradores PPU-ZW810E de 96 GB con tensor-parallel de 8 y pipeline-parallel de 2, en BF16. El tamaño del repositorio es de 806,8 GB, coherente con pesos completos en BF16.
- GPU recomendadas: el único procedimiento documentado usa hardware PPU-ZW810E. No se proporcionan recomendaciones para GPUs NVIDIA en la información disponible, aunque los pesos safetensors son exportables al stack vLLM estándar.
- GPU de consumo: con 403.397.928.944 parámetros totales no cabe en tarjetas de consumo (RTX 4090, 24 GB) sin una cuantización agresiva no documentada.
- Opciones de despliegue: imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-397b-a17b-zhenwu-20261223` (69,1 GB) con vLLM 0.32.0, FlagGems 5.5.0.dev0 y FlagTree 0.7.0+ppu3.6. Parámetros de servicio sugeridos: `--dtype bfloat16 --tensor-parallel-size 8 --pipeline-parallel-size 2 --max-model-len 65536 --max-num-seqs 32 --gpu-memory-utilization 0.8 --reasoning-parser qwen3` y `--compilation-config '{"mode":"none","cudagraph_mode":"FULL_DECODE_ONLY"}'`.
- Almacenamiento y red: se recomienda volumen persistente para los 806,8 GB de pesos (el procedimiento usa EFS montado) e `--shm-size 32g` además de dispositivos InfiniBand al lanzar el contenedor.
- Latencia y throughput: no disponibles; la model card no publica tiempos por token ni peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-zhenwu-FlagOS | 403.397.928.944 totales / 17B activos | No disponible; 65.536 en configuración de servicio | Apache 2.0 | MMLU 93,86; Math_500 98,00; MMBench-en 92; MMStar 74,17 | Hugging Face y ModelScope (FlagRelease) |
| Qwen3.5-397B-A17B (NVIDIA origin) | no detallado en la información disponible | no disponible | Apache 2.0 (según la model card) | MMBench_en 91,6; MMStar 73,33 (FlagEval) | Repositorio nativo; no listado aquí |
| Qwen3-VL | no detallado | no disponible | no disponible | Referencia de comparación; la model card afirma que Qwen3.5 la supera en razonamiento, código, agentes y comprensión visual | no disponible |

No se dispone de datos de otros modelos de la misma categoría (MoE de más de 300B con multimodal) para construir una comparativa con cifras.

## Limitaciones y advertencias

- Repositorio de 806,8 GB: descargar, almacenar y servir el modelo exige infraestructura considerable; no es viable en estaciones de trabajo convencionales.
- Contexto efectivo: la arquitectura admite atención lineal, pero la ventana de servicio publicada se limita a 65.536 tokens; ventanas mayores no están validadas en esta variante.
- Validación incompleta de esta ronda: la model card indica explícitamente que los resultados multimodales y AIME no se re-evaluaron en la última adaptación; no conviene asumir equivalencia completa con el baseline sin re-test.
- Idiomas: las etiquetas del Hub declaran solo chino e inglés; la afirmación de 201 idiomas proviene del anuncio del modelo base y no se acompaña de evaluación por idioma.
- Riesgo de alucinación: el modo de razonamiento y los benchmarks matemáticos altos no eliminan la tendencia a inventar hechos o citas; se requiere verificación en producción.
- Licencia Apache 2.0: permisiva para uso comercial, pero no se especifican en la información disponible las condiciones de la imagen Docker ni de los componentes FlagOS respecto a la redistribución del contenedor.
- Específico de hardware: los parámetros de arranque (blacklist de kernels FlagGems, paralelismo TP8×PP2, sockets bond0) están ajustados a PPU-ZW810E; trasladarlos a GPUs NVIDIA exige revisar toda la configuración.
- Metadatos incompletos: no hay información sobre cuantizaciones publicadas, formatos GGUF, tool calling documentado, sesgos conocidos ni límites de temperatura/tiempos; deben probarse en un entorno controlado antes de producción.
- Adopción baja en el Hub: 33 descargas y 0 likes en el momento de la captura; la serie de pruebas pública es reducida.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.5-397B-A17B-zhenwu-FlagOS
- FlagEval, evaluación de referencia NVIDIA: https://flageval.baai.ac.cn/#/eval/detail?id=4043
- Imagen Docker: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-397B-A17B-zhenwu-20261223
- Imagen base: harbor.baai.ac.cn/plugin/vllm-plugin-fl:v0.32.0-thead-ci
- Repositorios adicionales (papers, blogs, código de Qwen3.5): no disponibles en la información proporcionada
