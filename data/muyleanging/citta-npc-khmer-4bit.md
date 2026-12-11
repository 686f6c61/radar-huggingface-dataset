# muyleanging/Citta-NPC-Khmer-4bit

## Resumen

Citta-NPC-Khmer-4bit es una versión cuantizada a 4 bits del modelo base Citta-NPC-Khmer, publicada por el usuario muyleanging. Se trata de un modelo de generación de texto orientado específicamente a la interpretación de personajes no jugadores (NPC) en juegos de rol, con soporte bilingüe khmer-inglés y una clara orientación a la inferencia en dispositivo mediante el framework MLX de Apple. El modelo base está construido sobre la arquitectura Qwen2, según los tags del repositorio.

La relevancia de esta ficha radica en su nicho: es un modelo pequeño (aproximadamente 1.540 millones de parámetros según los pesos en safetensors) pensado para ejecutarse en hardware de consumo, incluidos dispositivos móviles y equipos Apple Silicon, con un tamaño de repositorio de 0,9 GB. La cuantización a 4 bits reduce el peso del modelo hasta unos 839 MB, lo que permite su despliegue en entornos con memoria limitada.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está etiquetado para generación de texto conversacional con salida estructurada en JSON, una característica habitual en sistemas de diálogo de videojuegos donde el estado del NPC debe gestionarse de forma programática. No obstante, la información pública disponible es muy escasa: no hay datos de benchmarks, ni detalles sobre el entrenamiento, ni documentación técnica más allá de la model card mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, según tags) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | Khmer (km), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo es Qwen2, un transformer decoder-only, tal y como indican los tags del repositorio. El modelo base Citta-NPC-Khmer fue aparentemente ajustado para tareas de rol e interpretación de NPC, aunque no se dispone de información sobre el proceso de entrenamiento: no se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

La versión aquí descrita es una cuantización a 4 bits realizada con MLX, el framework de Apple para aprendizaje automático en silicio de la compañía. Esta cuantización reduce el peso del modelo a aproximadamente 839 MB, lo que facilita su ejecución en dispositivos con memoria unificada limitada. No se detalla el esquema exacto de cuantización (por ejemplo, group size o si se aplicó cuantización solo a pesos lineales), ni se aportan métricas de degradación respecto al modelo completo.

## Capacidades

- Generación de texto conversacional orientada a diálogos de personajes no jugadores en juegos de rol.
- Salida estructurada en JSON, según los tags del repositorio, lo que permite gestionar el estado del NPC de forma programática.
- Soporte bilingüe khmer-inglés, con especial énfasis en el idioma khmer.
- Ejecución en dispositivo (on-device) mediante MLX, pensada para entornos móviles y Apple Silicon.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Diálogos de NPC en videojuegos de rol: el modelo puede generar respuestas de personajes en khmer e inglés, con salida JSON que permite integrar el estado conversacional en el motor del juego sin post-procesado complejo.
- Prototipado rápido de sistemas de diálogo en Apple Silicon: gracias a MLX y a su tamaño reducido (839 MB), se puede ejecutar localmente en un Mac para iterar sobre guiones y personalidades de NPC sin depender de la nube.
- Aplicaciones móviles de rol conversacional: el peso del modelo cabe en la memoria de dispositivos móviles modernos, lo que permite experiencias de juego sin conexión.
- Localización de contenido lúdico al khmer: el modelo puede emplearse para generar variantes de diálogo en khmer a partir de plantillas en inglés, aunque la calidad no está documentada.
- Educación lingüística o demostraciones de IA en khmer: sirve como ejemplo de modelo pequeño funcional en un idioma de bajos recursos, útil para talleres o investigación aplicada.
- Sistemas de entretenimiento interactivo con estado JSON: la salida estructurada facilita la integración en motores de juego que necesitan actualizar variables de estado (inventario, humor del NPC, etc.) a partir del texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB para la versión 4-bit, según el tamaño del repositorio.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no se garantiza compatibilidad con GPU NVIDIA o AMD al estar en formato MLX.
- Opciones de despliegue: MLX y el script de inferencia incluido en el repositorio del autor (`citta_npc.web`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Citta-NPC-Khmer-4bit | 1.540 M | No disponible | km, en | Apache 2.0 | safetensors (MLX) |
| Qwen2-1.5B | 1.540 M | 32.768 tokens (versión original) | Multilingüe | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Inglés | Apache 2.0 | safetensors, GGUF |

La comparación con Qwen2-1.5B es pertinente porque el modelo aquí descrito se basa en esa arquitectura, aunque no se dispone de datos que confirmen la longitud de contexto efectiva tras el ajuste. TinyLlama-1.1B se incluye como referencia de modelo pequeño de propósito general, pero no está especializado en khmer ni en NPC. No se conocen otros modelos comparables específicos para NPC en khmer.

## Limitaciones y advertencias

- Información técnica muy limitada: no se documentan datos de entrenamiento, contexto máximo, ni evaluación de calidad, lo que dificulta estimar su fiabilidad en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; no se ha evaluado su tasa de error en dominios concretos.
- Sesgos potenciales derivados del corpus de entrenamiento, desconocido; especialmente relevante en un modelo orientado a un idioma de bajos recursos como el khmer.
- Limitaciones de idioma: solo se declaran khmer e inglés; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no están documentados, por lo que conviene verificar la procedencia de los mismos.
- Compatibilidad limitada: el formato MLX restringe su uso a hardware Apple; no hay versiones GGUF ni compatibilidad con ecosistemas NVIDIA.
- Sin soporte documentado de tool calling ni agentes, lo que limita su integración en pipelines complejos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- [Hugging Face: muyleanging/Citta-NPC-Khmer-4bit](https://huggingface.co/muyleanging/Citta-NPC-Khmer-4bit)
- [Modelo base: muyleanging/Citta-NPC-Khmer](https://huggingface.co/muyleanging/Citta-NPC-Khmer)
- [Repositorio GitHub: MuyleangIng/Citta-NPC-Khmer](https://github.com/MuyleangIng/Citta-NPC-Khmer)
