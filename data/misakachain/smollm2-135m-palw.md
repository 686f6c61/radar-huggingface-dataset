# Misakachain/SmolLM2-135M-PALW

## Resumen

SmolLM2-135M-PALW es una conversión del modelo SmolLM2-135M de Hugging Face TB a un formato propietario de inferencia entera determinista denominado PALW, realizada por el autor Misakachain. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto derivado que empaqueta los pesos del SmolLM2-135M original en contenedores con formato `.palwtir`, `.palwart` y `.palwseg`, junto con sumas de verificación SHA256. El objetivo declarado es ejecutar el modelo en un entorno de "clase Testnet-12" con una ventana de contexto de 8192 tokens.

El modelo base, SmolLM2-135M, es un transformer decoder-only de 135 millones de parámetros desarrollado por Hugging Face, pensado para ejecución en dispositivos con recursos muy limitados. La conversión mantiene la licencia Apache 2.0 del original y no aporta información sobre cambios en los pesos más allá del cambio de formato.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, no incluye pipeline declarado, no especifica idiomas y la model card se centra en identificadores de un sistema de contenedores y ledger (class ID, inventory root, container root) más que en las capacidades del modelo. Los datos técnicos del modelo subyacente se describen a partir de lo conocido de SmolLM2-135M y de lo que la model card indica explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M); formato de inferencia entera determinista PALW |
| Parámetros totales | 135 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (según la model card, para la clase Testnet-12) |
| Tipos de cuantización | no disponible; el formato PALW se describe como "deterministic integer inference format" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.palwtir`, `.palwart`, `.palwseg` (contenedores PALW); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros. Esta conversión no documenta ningún reentrenamiento ni ajuste fino adicional: la model card indica únicamente una conversión de formato a inferencia entera determinista para la clase Testnet-12, con contexto de 8192 tokens. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en esta versión.

La innovación declarada es el propio formato PALW: un artefacto de clase registrada (`model.palwtir`), un índice de contenedor de replay (`smollm2-135m-t12.palwart`) y un segmento (`smollm2-135m-t12.00000.palwseg`), con verificación mediante `shasum -a 256 -c SHA256SUMS`. La model card menciona identificadores de ledger (class ID, inventory root, container root en DAA 29281) y advierte de que la publicación no concede permisos de admisión de modelo, autorización de minería ni estado de mercado POSITION. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto: hereda las capacidades del SmolLM2-135M original, orientadas a tareas ligeras de lenguaje.
- Razonamiento y código: capacidades limitadas por el tamaño de 135M parámetros; no hay datos específicos publicados para esta conversión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales: ejecución en formato de inferencia entera determinista PALW con contexto de 8192 tokens y verificación por checksums.

## Casos de uso

- Inferencia determinista en entornos de testnet: el formato PALW y los checksums SHA256 permiten reproducir exactamente la ejecución del modelo en un nodo de la clase Testnet-12, útil para validación y auditoría de resultados.
- Verificación de integridad de artefactos: el flujo `shasum -a 256 -c SHA256SUMS` sobre los tres ficheros permite comprobar que los pesos descargados no han sido alterados antes de desplegarlos.
- Pruebas de integración de un runtime PALW: sirve como caso de prueba mínimo (135M) para validar la carga de `model.palwtir`, el índice `.palwart` y el segmento `.palwseg` en `palw-runtime/`.
- Prototipado de pipelines de lenguaje en hardware muy limitado: al derivar de un modelo de 135M, puede ejecutarse en CPU o GPUs de gama baja para tareas de generación de texto simple.
- Evaluación de compatibilidad de contenedores: útil para comprobar la vinculación de contenedor activo, admisión de modelo y estado de mercado POSITION en el ledger seleccionado antes de operar.
- Reproducibilidad en investigación: el carácter determinista del formato facilita repetir experimentos con resultados idénticos, algo poco habitual en inferencia en coma flotante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el formato PALW; para el SmolLM2-135M original en precisión completa se estima por debajo de 1 GB, y menos aún en cuantizaciones de 8 o 4 bits.
- GPU recomendadas: no disponibles para PALW; el modelo base cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, aunque el runtime PALW no está documentado en este repositorio.
- Opciones de despliegue: `palw-runtime/` según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-PALW | 135M | 8192 | Apache 2.0 | PALW | Repo con 0 descargas |
| SmolLM2-135M (original) | 135M | 8192 | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |
| SmolLM2-360M | 360M | 8192 | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |

La comparación con otros modelos de la misma categoría (Qwen2.5-0.5B, TinyLlama-1.1B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no declara pipeline, idiomas ni datos de benchmarks; la evaluación práctica es imposible sin el runtime PALW.
- La model card advierte explícitamente de que la publicación no concede permisos de admisión de modelo, autorización de minería ni estado de mercado POSITION; es necesario comprobar el ledger activo antes de usar el artefacto.
- El formato PALW es propietario y no estándar: no es compatible con ecosistemas como transformers, llama.cpp u Ollama sin el runtime específico.
- Riesgo de alucinación y sesgos: los del SmolLM2-135M original, agravados por el tamaño reducido del modelo.
- El contexto de 8192 tokens se declara para la clase Testnet-12; no se confirma que el modelo base lo soporte de forma nativa en todos los casos.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del ledger y del sistema MISAKA pueden añadir condiciones adicionales no documentadas aquí.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Misakachain/SmolLM2-135M-PALW
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
