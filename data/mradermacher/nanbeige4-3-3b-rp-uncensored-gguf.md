# mradermacher/Nanbeige4.3-3B-RP-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-RP-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo master-is-six/Nanbeige4.3-3B-RP-Uncensored, un ajuste fino orientado a roleplay y escritura creativa sin restricciones de rechazo (uncensored/abliterated) construido sobre la familia Nanbeige 4.3 de 3B parámetros. El repositorio lo publica mradermacher, especialista en cuantizaciones GGUF, y ofrece una batería completa de cuantizaciones estáticas (de Q2_K a f16) para facilitar su despliegue en hardware de consumo.

El modelo subyacente emplea una arquitectura de tipo looped-transformer (transformer con capas recurrentes) y declara una longitud de contexto de hasta 512k tokens, según las etiquetas del repositorio. Está afinado específicamente para conversación multi-turno, interpretación de personajes y narrativa creativa, con soporte de inglés y chino. La variante "Uncensored" implica que se han eliminado o reducido los mecanismos de rechazo, lo que lo hace adecuado para aplicaciones de ficción y entretenimiento, pero exige controles de seguridad externos en producción.

Su relevancia actual radica en que ofrece contexto muy largo en un tamaño de 3B, lo que permite ejecutarlo en GPU de consumo o incluso en CPU con cuantizaciones bajas, manteniendo capacidades de conversación extendida. La licencia Apache 2.0 facilita el uso comercial, aunque las implicaciones de la eliminación de rechazos deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con capas recurrentes), según etiquetas del repositorio |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512k tokens (según etiqueta "512k"; no verificado en model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); existen cuantizaciones imatrix en repositorio separado |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base Nanbeige4.3 emplea una arquitectura de tipo looped-transformer, en la que un conjunto de capas se reutiliza de forma iterativa para incrementar la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. Esta aproximación permite alcanzar ventanas de contexto muy grandes (hasta 512k tokens según las etiquetas) con un recuento de parámetros reducido. No se dispone de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación empleadas (RLHF, DPO u otras) en la información proporcionada.

El ajuste fino de master-is-six se orienta a roleplay y escritura creativa, e incorpora técnicas de "abliteration" para eliminar los comportamientos de rechazo del modelo base. El repositorio de mradermacher solo contiene las cuantizaciones estáticas generadas a partir de los pesos originales; no se documentan procesos adicionales de entrenamiento ni de calibración más allá de la conversión a GGUF. Existe un repositorio paralelo con cuantizaciones ponderadas/imatrix para quienes prioricen la fidelidad en cuantizaciones bajas.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en coherencia de personaje y estilo narrativo.
- Escritura creativa: ficción, narrativa interactiva y diálogos de rol.
- Contexto largo (hasta 512k tokens según etiquetas), útil para mantener historiales extensos de conversación o documentos narrativos largos.
- Modo dual sin rechazos (dual-mode-uncensored): el modelo no aplica negativas de seguridad internas, lo que permite contenido adulto o sensible bajo responsabilidad del operador.
- Soporte bilingüe inglés-chino.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Integración con frontends de rol como SillyTavern (etiqueta sillytavern).
- Orientado a edge AI: cuantizaciones desde 1,9 GB permiten ejecución en dispositivos modestos.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo puede gestionar sesiones largas de interpretación de personajes manteniendo el contexto gracias a su ventana extendida; las cuantizaciones Q4_K_M (2,7 GB) permiten ejecutarlo en GPU de consumo.
- Escritura creativa asistida: útil para generar borradores de ficción, diálogos y tramas sin las restricciones de rechazo de modelos alineados convencionalmente, con la supervisión editorial correspondiente.
- Frontends de rol tipo SillyTavern: el modelo está etiquetado explícitamente para este ecosistema, por lo que se integra directamente como backend de personajes.
- Prototipado de chatbots de entretenimiento: con contexto de 512k tokens, puede mantener historiales de conversación muy largos sin truncamiento agresivo, adecuado para demos de experiencias inmersivas.
- Despliegue en edge o hardware limitado: las cuantizaciones Q2_K (1,9 GB) y Q3_K_S (2,1 GB) permiten inferencia en CPU o GPU con poca VRAM, útil para aplicaciones offline o embebidas.
- Investigación sobre alineación y rechazo: al ser una variante abliterated, sirve como objeto de estudio para comparar comportamientos de rechazo frente al modelo base.
- Generación de narrativa bilingüe inglés-chino: para proyectos de ficción o localización que requieran ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: ~1,9 GB de pesos; ~2,5-3 GB de VRAM total con overhead de contexto.
  - Q4_K_M: ~2,7 GB de pesos; ~3,5-4,5 GB de VRAM total.
  - Q8_0: ~4,5 GB de pesos; ~5,5-6,5 GB de VRAM total.
  - f16: ~8,4 GB de pesos; ~9-10 GB de VRAM total.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4-Q8; A100/H100 no son necesarias para este tamaño, aunque pueden usarse para servir múltiples instancias.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB con cuantizaciones Q2/Q3 hasta 8-10 GB para f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; también vLLM/TGI si se convierte a otros formatos (no incluidos en este repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored (este) | ~4,17B | 512k (según etiqueta) | Apache 2.0 | GGUF | Roleplay sin rechazos, bilingüe en/zh |
| Modelos RP de 3B tipo Llama-3.2-3B-Instruct | ~3,2B | 128k | Llama 3.2 Community | GGUF/safetensors | Alineado con rechazos, contexto menor |
| Qwen2.5-3B-Instruct | ~3,1B | 32k (128k en variantes) | Apache 2.0 | GGUF/safetensors | Multilingüe amplio, alineado |
| Phi-3.5-mini-instruct | ~3,8B | 128k | MIT | GGUF/safetensors | Buen razonamiento, sin modo uncensored |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": no aplica rechazos de seguridad internos, por lo que puede generar contenido sensible, adulto o dañino; requiere filtros y moderación externos en producción.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de conocimiento factual.
- El contexto de 512k está declarado en etiquetas pero no verificado en la model card; el rendimiento real en ventanas extremas puede degradarse.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no asumirlas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos traslada toda la responsabilidad legal y ética al operador.
- El repositorio ocupa 37,8 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No hay resultados de benchmarks publicados que permitan validar la calidad frente a alternativas.
- Fecha de creación del repositorio (2026-12-11) posterior a la información de referencia; verificar vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Nanbeige4.3-3B-RP-Uncensored-i1-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-RP-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
