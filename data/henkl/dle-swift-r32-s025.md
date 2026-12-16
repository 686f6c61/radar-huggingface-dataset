# Henkl/DLE-Swift-r32-s025

## Resumen

DLE-Swift-r32-s025 es un adaptador LoRA de rango 32 sobre la cabeza de salida (output head) del modelo Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF, un checkpoint cuantizado de Qwen4 con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos. Lo desarrolla el usuario Henkl y su objetivo es mejorar la generación de texto en neerlandés sin reentrenar el modelo completo, modificando únicamente la proyección de salida.

El adaptador se distribuye como factores en formato `.npz` (no como pesos GGUF completos) y está pensado para fusionarse de forma offline con el primer shard del checkpoint base en cuantización Q6_K, con una escala recomendada de 0,25. El repositorio no contiene el modelo base y el adaptador no funciona de forma autónoma.

Su relevancia radica en el método: entrenamiento sobre activaciones cacheadas de la última capa normalizada y logits top-128, sin cargar el modelo completo durante el entrenamiento, y una integración offline que verifica que todos los tensores no objetivo permanecen idénticos byte a byte. La mejora observada en neerlandés es modesta y no está establecida estadísticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 32 sobre la proyección de salida de un modelo base MoE (Qwen4) |
| Parametros totales | No disponible para el adaptador; el modelo base declara 35B (35B-A3B) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens anunciados en el runtime de servicio del modelo base |
| Tipos de cuantizacion | El adaptador se integra sobre Q6_K en `output.weight`; el base se distribuye en IQ3_XXS (shard probado) y Q8_0 (PLE/ngram) |
| Idiomas soportados | Neerlandés (nl), inglés (en), portugués (pt) |
| Licencia | CC-BY-SA-4.0 (adaptador); el base y el repo de cuantización Swift declaran Apache-2.0 |
| Formato de pesos | Adaptador en `.npz` (factores sin escalar); modelo base en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que actúa exclusivamente sobre `output.weight` del modelo base. El modelo base es un Qwen4 MoE de 35B totales y 3B activos, en una variante "abliterated" (sin mecanismos de rechazo) cuantizada por el proyecto Swift con formato GSQ-RCO. El adaptador no modifica ninguna otra capa: el flujo de fusión selecciona solo `output.weight`, aplica cuantización Q6_K y mantiene el resto de tensores byte a byte idénticos.

El entrenamiento se realizó sobre estados ocultos finales normalizados cacheados y los logits top-128 de posiciones objetivo con teacher forcing, usando 5.000 ejemplos en neerlandés. Hiperparámetros: rango 32, learning rate 3e-4, weight decay 1e-4. Las fuentes de datos son GPT-NL/SFT-Dataset (CC-BY-4.0), RheinIndustries/EuroGEC-Real-12L (CC-BY-SA-4.0), ariazevedo/LusoSupport-PT (CC-BY-4.0) y controles/prompts propios (CC0-1.0). No se usaron chats privados ni datos de pacientes. La evaluación se hizo sobre un holdout neerlandés cacheado independiente.

## Capacidades

- Generación de texto en neerlandés, inglés y portugués (el foco de mejora es el neerlandés).
- Mejora de la distribución de salida en la proyección final mediante el adaptador de rango 32.
- Compatibilidad con el modo Thinking Medium del modelo base (usado en las pruebas de decodificación).
- Soporte de decodificación especulativa MTP del modelo base (61,94 % de tokens draft aceptados en las pruebas).
- Tool calling: una prueba sintética de esquema de tool-call pasó.
- Capacidad de visión: no resuelta; una petición de visión 512x512 devolvió HTTP 400 tanto en base como en candidato.
- No es un modelo autónomo: requiere fusión offline con el checkpoint base.

## Casos de uso

- Mejora de generación en neerlandés en producción: fusionar el adaptador a escala 0,25 sobre el shard Q6_K del base para refinar la distribución de salida en tareas de texto neerlandés, aprovechando que la integración offline elimina la aplicación de LoRA en tiempo de inferencia.
- Investigación reproducible de adaptadores de output head: el método (activaciones cacheadas, ajuste de baja dimensión sin cargar el modelo completo) sirve como referencia para experimentos de bajo coste en modelos MoE grandes.
- Servicio multilingüe nl/en/pt: el modelo base soporta los tres idiomas y el adaptador refuerza el neerlandés, útil en asistentes o generación de contenido para mercados neerlandófono, anglófono y lusófono.
- Pipelines con contexto largo: el runtime del base anuncia 262.144 tokens de contexto, adecuado para resumen o análisis de documentos extensos en neerlandés.
- Experimentación con decodificación especulativa: el base con MTP1 y KV en Q8 permite evaluar throughput en entornos con VRAM limitada (muestra de 11.182 MiB en RTX 3060 12 GB).
- Evaluación de tool calling y agentes: el base admite esquemas de tool-call (una prueba sintética pasó), utilizable en prototipos de agentes con verificación adicional.
- Control de calidad de cuantizaciones: el flujo de fusión reporta error de cuantización y verifica SHA-256 de tensores no objetivo, útil para auditorías de checkpoints cuantizados.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Holdout neerlandés (NLL candidato top-128) | -8,47 % | Adaptador rango 32 sin fusionar, escala 1,0; no es perplejidad de vocabulario completo ni mide el merge Q6_K a escala 0,25 |
| Decodificación offline Q6_K escala 0,25 | 86,0 tok/s vs 85,8 tok/s base (+0,23 %) | Mediana en cinco prompts Thinking Medium; dentro de la variación de medida |
| MTP tokens draft aceptados | 3.759/6.069 (61,94 %) | Nueve peticiones candidatas; Q8 KV, MTP1, contexto 262.144 |
| Uso de GPU muestreado | 11.182 MiB en base y candidato | Punto de muestra en RTX 3060 12 GB, no pico medido |
| Finalización normal a escala 0,25 | 3/3 prompts cortos nl/en/pt y 5/5 largos | A escala 1,0: 15/18 generaciones alcanzaron el límite de salida |
| LoRA en runtime (escalas 0,25 y 0,5) | ~39 % más lento en mediana de decodificación | No describe el checkpoint fusionado offline |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el base en IQ3_XXS con Q8 KV y MTP1 muestreó 11.182 MiB en RTX 3060 12 GB (punto de muestra, no pico).
- GPU recomendadas: RTX 3060 12 GB como mínimo probado; para contexto de 262.144 tokens se requiere más VRAM que la muestreada.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB con la configuración probada (IQ3_XXS, Q8 KV, MTP1).
- Opciones de despliegue: llama.cpp/GGUF (formato del base); la fusión se realiza con `scripts/merge_output_q6k.py` del repo DLE-LoRA usando `libggml-base.so`.
- Latencia y throughput: 86,0 tok/s de mediana en decodificación con el merge offline a escala 0,25 (vs 85,8 tok/s base) en cinco prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DLE-Swift-r32-s025 (adaptador) | LoRA r32 sobre output head; base 35B-A3B | 262.144 (base) | CC-BY-SA-4.0 | Hugging Face, requiere base |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible en la ficha | Apache-2.0 (declarado) | Hugging Face |
| UkisAI/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible en la ficha | No disponible | Hugging Face (PLE Q8_0) |

No se dispone de comparativas de rendimiento con otros adaptadores neerlandeses en la información proporcionada.

## Limitaciones y advertencias

- La mejora en neerlandés natural a escala 0,25 fue modesta en revisión humana y no está establecida estadísticamente.
- El -8,47 % de NLL es una métrica top-128 sobre activaciones cacheadas del adaptador sin fusionar a escala 1,0; no debe interpretarse como mejora garantizada en generación libre ni como resultado del merge Q6_K a escala 0,25.
- A escala 1,0, 15 de 18 generaciones registradas alcanzaron el límite de salida; el autor recomienda evitar esa escala.
- El adaptador no es un modelo autónomo: requiere el checkpoint base exacto (revisión `645a92e031fa369bb9ac4fbd088a0d5fb6e05953`) y un segundo shard y PLE compatibles.
- La licencia CC-BY-SA-4.0 del adaptador es más restrictiva que la Apache-2.0 del base, por la fuente de entrenamiento EuroGEC con ShareAlike; revisar obligaciones de atribución y compartición para uso comercial.
- La compatibilidad con visión no está resuelta: una petición 512x512 devolvió HTTP 400 en base y candidato.
- Inglés, portugués, código y calidad general de tareas no han recibido evaluación a gran escala.
- El modelo base es una variante "abliterated" sin mecanismos de rechazo, lo que implica riesgo de contenido inapropiado y necesidad de filtros adicionales en producción.
- El uso de LoRA en runtime es aproximadamente un 39 % más lento; solo el merge offline evita esa penalización.
- El repo del adaptador ocupa 0,0 GB y no incluye datos de entrenamiento ni el modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Henkl/DLE-Swift-r32-s025
- Modelo base: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Repo de cuantización Swift con PLE Q8: https://huggingface.co/UkisAI/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio del proyecto DLE-LoRA: https://github.com/Henkster72/DLE-LoRA
- Atribución de datos: https://github.com/Henkster72/DLE-LoRA/blob/main/DATA-ATTRIBUTION.md
