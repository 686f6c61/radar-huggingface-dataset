# mradermacher/Spirit-SmolLM2-360M-Kids-Companion-GGUF

## Resumen

Spirit-SmolLM2-360M-Kids-Companion es un modelo de lenguaje conversacional afinado para interacciones con ninos, construido sobre la arquitectura SmolLM2 de Hugging Face. El modelo original fue desarrollado por SohaibBazaz y esta disenado especificamente como companero conversacional infantil, con un enfoque en seguridad infantil (child-safety) y un proceso de alineacion mediante SFT y DPO. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher para facilitar su despliegue en entornos con recursos limitados.

Con 361.822.080 parametros (aproximadamente 362 millones), este modelo pertenece a la categoria de modelos pequenos optimizados para edge computing. Su tamano reducido permite ejecutarlo en dispositivos de consumo, incluidos telefonos moviles y Raspberry Pi, lo que lo hace adecuado para asistentes de voz y aplicaciones embebidas. La licencia Apache 2.0 facilita su uso comercial y modificacion.

La relevancia de este modelo radica en su especializacion: no es un modelo generalista, sino un companero conversacional para ninos con salvaguardas de seguridad incorporadas. Esto lo posiciona en un nicho concreto de aplicaciones educativas y de entretenimiento infantil donde la seguridad y el control del contenido son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en SmolLM2) |
| Parametros totales | 361.822.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura SmolLM2, un transformer decoder-only disenado por Hugging Face para eficiencia en dispositivos con recursos limitados. SmolLM2 emplea tecnicas como Grouped Query Attention (GQA) y un tokenizador optimizado para reducir el coste computacional manteniendo un rendimiento competitivo en su rango de tamano. El modelo cuenta con aproximadamente 362 millones de parametros.

El proceso de entrenamiento del modelo base Spirit-SmolLM2-360M-Kids-Companion incluye dos fases de alineacion: Supervised Fine-Tuning (SFT) y Direct Preference Optimization (DPO). La fase de SFT adapta el modelo base a conversaciones orientadas a ninos, mientras que la fase de DPO refina las preferencias de respuesta para alinear el comportamiento del modelo con los objetivos de seguridad infantil. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles especificos del proceso de alineacion en la informacion proporcionada.

La cuantizacion GGUF realizada por mradermacher es de tipo estatico (static quants), sin cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion. Los archivos GGUF van desde 0,3 GB (Q2_K) hasta 0,8 GB (f16), lo que permite un despliegue versatil segun los recursos disponibles.

## Capacidades

- Generacion de texto conversacional en ingles orientada a interacciones con ninos.
- Dialogo multi-turno con un tono adaptado a audiencias infantiles.
- Capacidades de seguridad infantil incorporadas mediante alineacion SFT y DPO.
- Disenado para su uso como companero conversacional (kids companion) y asistente de voz.
- Optimizado para edge computing y despliegue en dispositivos con recursos limitados.
- Compatible con llama.cpp y el ecosistema GGUF para inferencia local.
- Soporte de conversacion en ingles unicamente.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se ha documentado soporte de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Companero conversacional infantil en dispositivos moviles: el modelo puede ejecutarse en telefonos y tabletas mediante llama.cpp u Ollama gracias a su tamano reducido (0,3-0,5 GB en cuantizaciones Q4/Q5), ofreciendo conversaciones adaptadas a ninos sin necesidad de conexion a internet.

- Asistente de voz para juguetes inteligentes: con 362 millones de parametros y cuantizacion Q4_K_M (0,4 GB), el modelo cabe en hardware embebido como Raspberry Pi o microcontroladores de gama alta, permitiendo integrarlo en juguetes conectados con reconocimiento de voz y sintesis de habla.

- Aplicaciones educativas interactivas: el modelo puede gestionar dialogos guiados en aplicaciones de aprendizaje infantil, manteniendo conversaciones multi-turno con un tono apropiado y salvaguardas de contenido integradas mediante el entrenamiento DPO.

- Prototipado rapido de asistentes conversacionales: los desarrolladores pueden usar las cuantizaciones GGUF para validar rapidamente ideas de producto conversacional en local antes de escalar a modelos mayores, gracias a la facilidad de despliegue con llama.cpp.

- Investigacion en seguridad infantil en IA: el modelo sirve como caso de estudio para investigar tecnicas de alineacion (SFT + DPO) aplicadas a modelos pequenos con objetivos de seguridad especificos, permitiendo experimentar con variantes y evaluar comportamientos.

- Despliegue en entornos con privacidad estricta: al ejecutarse completamente en local sin necesidad de API externa, el modelo es adecuado para aplicaciones donde los datos de menores no deben salir del dispositivo, como juguetes o aplicaciones educativas con requisitos de cumplimiento normativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB (Q2_K/Q3_K_S/IQ4_XS), 0,4 GB (Q4_K_S/Q4_K_M/Q5_K_S/Q5_K_M), 0,5 GB (Q6_K/Q8_0) y 0,8 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo esta pensado para ejecucion en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) y en hardware integrado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano reducido (362M parametros), se espera una latencia baja en CPU moderna, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spirit-SmolLM2-360M-Kids-Companion (este) | 362M | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en seguridad infantil, solo ingles |
| SmolLM2-360M (base) | 362M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista de Hugging Face, sin especializacion infantil |
| Qwen2.5-0.5B | 494M | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Multilingue, mayor contexto, proposito general |
| TinyLlama-1.1B | 1.1B | 2K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Mayor tamano, proposito general, sin especializacion |

La comparativa se limita a modelos de la misma categoria (menos de 1.500 millones de parametros). El modelo destaca por su especializacion en seguridad infantil, pero carece del soporte multilingue y el contexto extendido de alternativas como Qwen2.5-0.5B. Los datos de contexto de SmolLM2 y de este modelo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Al estar especializado en conversaciones infantiles, su rendimiento en tareas generales (codigo, matematicas, razonamiento complejo) sera limitado en comparacion con modelos generalistas del mismo tamano.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 362M parametros; las respuestas pueden contener informacion incorrecta o inventada.
- Aunque el modelo ha sido entrenado con SFT y DPO para seguridad infantil, no se han publicado evaluaciones independientes de seguridad que garanticen un filtrado completo de contenido inapropiado. Se recomienda implementar capas adicionales de moderacion en produccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- No se dispone de informacion sobre sesgos especificos del modelo; como modelo entrenado principalmente en ingles, puede reflejar sesgos culturales y linguisticos de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el desarrollador no ofrece garantias sobre el comportamiento del modelo en produccion.
- Las cuantizaciones son estaticas (sin imatrix), por lo que las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de las respuestas.
- No se ha documentado soporte de tool calling ni capacidades de agente, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Spirit-SmolLM2-360M-Kids-Companion-GGUF
- Modelo base: https://huggingface.co/SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Spirit-SmolLM2-360M-Kids-Companion-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
