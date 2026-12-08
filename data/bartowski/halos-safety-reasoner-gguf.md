# bartowski/Halos-Safety-Reasoner-GGUF

## Resumen

Halos-Safety-Reasoner es un modelo de visión-lenguaje desarrollado por NVIDIA, afinado a partir de Qwen3.5-9B, cuyo propósito es revisar grabaciones de simulación de conducción autónoma y dictaminar si el vehículo ego (el vehículo controlado por el sistema) causó una colisión o se salió de la vía. Para cada veredicto, el modelo cita las observaciones de las cámaras y de la vista aérea (bird's-eye-view) que respaldan su conclusión, lo que lo convierte en una herramienta de evaluación de seguridad para pipelines de simulación.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y procesa entradas multimodales de texto e imagen. Su relevancia radica en que automatiza una tarea de auditoría que tradicionalmente requiere revisión manual: determinar la causalidad de un incidente en una simulación de conducción y justificarla con evidencia visual trazable.

Esta ficha corresponde a la cuantización GGUF publicada por bartowski, que permite ejecutar el modelo en llama.cpp con distintos niveles de compresión, desde bf16 completo (17,92 GB) hasta cuantizaciones de 4 bits (en torno a 5,5-6,2 GB), facilitando su despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer, afinada desde Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); requiere archivo mmproj para entrada de imagen |

## Arquitectura y entrenamiento

El modelo es un sistema de visión-lenguaje construido sobre Qwen3.5-9B, al que NVIDIA ha afinado para la tarea específica de revisión de seguridad en simulación de conducción. Procesa entradas de texto e imagen: recibe grabaciones de simulación (cámaras y vista aérea) y produce un veredicto razonado sobre la causalidad de una colisión o salida de vía, citando las observaciones visuales que lo sustentan. La model card indica que soporta etiquetas think para el razonamiento previo a la respuesta y que no emplea decodificación especulativa.

Las cuantizaciones de bartowski se han generado con llama.cpp (release b13019) utilizando imatrix, lo que mejora la calidad de las cuantizaciones de baja precisión al calibrar con datos representativos. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de texto e imagen.
- Revisión de grabaciones de simulación de conducción: dictamina si el vehículo ego causó una colisión o se salió de la vía.
- Razonamiento con citación de evidencia visual (cámaras y vista aérea) detrás de cada veredicto.
- Modo de razonamiento mediante etiquetas think antes de la respuesta final.
- Soporte de tool calling / function calling con formato XML específico (bloques tool_call y function).
- Capacidad conversacional multi-turno.
- Soporte de entrada de imagen mediante archivo mmproj en el despliegue GGUF.
- Idioma: inglés.

## Casos de uso

- Auditoría automatizada de simulaciones de conducción: el modelo revisa grabaciones de simulación y determina la causalidad de colisiones o salidas de vía, sustituyendo la revisión manual y citando las observaciones de cámara y vista aérea que respaldan cada veredicto.
- Evaluación de seguridad en pipelines de desarrollo de conducción autónoma: se integra en el ciclo de validación para clasificar incidentes y priorizar los casos que requieren inspección humana, gracias a su capacidad de razonamiento multimodal.
- Análisis de causa raíz en pruebas de regresión: al comparar escenarios de simulación, el modelo puede señalar qué evidencia visual sustenta cada fallo, facilitando la depuración de políticas de conducción.
- Generación de informes de incidentes: produce veredictos razonados y trazables que pueden incorporarse a documentación de seguridad o a informes regulatorios internos.
- Etiquetado y anotación asistida de datasets de conducción: el modelo puede preclasificar episodios de simulación y generar justificaciones que sirvan como borrador para anotadores humanos.
- Despliegue en entornos con hardware limitado: las cuantizaciones de 4 bits (en torno a 5,5-6,2 GB) permiten ejecutar el modelo en GPUs de consumo mediante llama.cpp para prototipos y pruebas locales.
- Integración en herramientas conversacionales con tool calling: el soporte de function calling permite conectar el modelo con APIs externas para recuperar datos o registrar veredictos en un sistema de gestión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: bf16 aproximadamente 18 GB; Q8_0 aproximadamente 9,5 GB; Q6_K aproximadamente 7,8 GB; Q5_K_M aproximadamente 6,9 GB; Q4_K_M aproximadamente 5,8 GB; Q4_K_S aproximadamente 5,5 GB. Añadir espacio adicional para el archivo mmproj y el contexto.
- GPU recomendadas: para bf16, GPUs de 24 GB o más (RTX 4090, A100, H100); para cuantizaciones de 4-6 bits, GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) pueden ser suficientes.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4-6 bits con GPUs de 8 GB o más, ajustando el tamaño de contexto.
- Opciones de despliegue: llama.cpp (versión b13019 o superior), Ollama y otros frontends compatibles con GGUF; requiere el archivo mmproj para entrada de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halos-Safety-Reasoner (esta ficha) | ~9B | No disponible | Texto e imagen | openmdw-1.1 | GGUF en Hugging Face |
| Qwen3.5-9B (modelo base) | ~9B | No disponible | Texto e imagen | No disponible | No disponible |
| Alternativas de revisión de seguridad en conducción | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en revisión de simulaciones de conducción; su rendimiento fuera de ese dominio no está documentado.
- Idioma limitado al inglés, lo que restringe su uso en entornos hispanohablantes sin traducción previa.
- Riesgo de alucinación inherente a los modelos de lenguaje: los veredictos y las citas de evidencia visual deben validarse en contextos críticos de seguridad.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan aquí sus restricciones concretas.
- La longitud de contexto no está especificada, lo que dificulta planificar el procesamiento de grabaciones largas.
- El despliegue GGUF requiere el archivo mmproj para funcionalidad de imagen; sin él, el modelo solo procesa texto.
- No se han publicado benchmarks que permitan comparar su precisión frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Halos-Safety-Reasoner-GGUF
- Modelo base: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- llama.cpp (release b13019): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
