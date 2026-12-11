# cosmicoptima/computer-run1-step340

## Resumen

computer-9 (publicado originalmente como `computer-run1-step340`) es un modelo de lenguaje de 70.553.706.496 parámetros derivado de cosmicoptima/computer-7 mediante un proceso de aprendizaje por refuerzo con auto-preferencia en línea (online self-preference RL). El autor es el usuario cosmicoptima de Hugging Face y el modelo se distribuye bajo licencia llama3.1. Resuelve un problema concreto de alineación: ajustar la política de un modelo base con señal de preferencia generada por una copia congelada del propio modelo, sin depender de anotadores humanos en cada paso.

El entrenamiento consistió en 340 pasos de RL en los que un Computer-7 congelado leía ocho turnos hermanos y elegía el que prefería, bajo una constitución de cuatro líneas para los pasos 0-160 y seis marcos ponderados a partir de ahí. Las ventajas dentro de cada bifurcación entrenaron la política con REINFORCE y una penalización KL respecto a la inicialización. El asiento de usuario lo ocupó el simulador `sundry-1`.

Es relevante ahora como ejemplo de un linaje de iteraciones de alineación publicadas de forma abierta (computer-9c, 9d, 9e y las ejecuciones step180-240), que permite estudiar cómo evoluciona un modelo de 70B bajo RL auto-referencial. No es un modelo de propósito general listo para producción: su formato de prompt es un protocolo de texto plano propio y su pipeline no está declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags `llama` y licencia llama3.1); detalles internos no disponibles |
| Parámetros totales | 70.553.706.496 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; pesos publicados en bf16 safetensors |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de cosmicoptima/computer-7 y conserva su arquitectura de transformer tipo Llama, con 70.553.706.496 parámetros. La model card no detalla la composición del dataset de preentrenamiento del modelo base ni el número de tokens, y tampoco especifica innovaciones de atención o decodificación. Lo que sí documenta es la fase de ajuste: 340 pasos de RL con auto-preferencia en línea, donde una copia congelada de Computer-7 actúa como evaluador de ocho respuestas candidatas por bifurcación.

La señal de recompensa se define mediante una constitución de cuatro líneas durante los primeros 160 pasos y seis marcos ponderados después. La optimización usa REINFORCE con ventajas calculadas dentro de cada bifurcación y una divergencia KL respecto a la política inicial como regularizador. El entorno de conversación lo genera el simulador `sundry-1`, que ocupa el rol de usuario. El resultado es una política desplazada respecto al modelo base hacia las preferencias del evaluador congelado, no un modelo entrenado con preferencias humanas directas.

## Capacidades

- Generación de texto conversacional en un formato propietario de texto plano: cabecera de documento, línea `Full conversation with Model C:` y turnos `**User:**` / `**Model C:**`, sin plantilla de chat.
- Razonamiento multi-turno dentro de ese formato, con parada en la secuencia `\n\n**User:**`.
- Ajuste por preferencia auto-referencial: el modelo ha sido optimizado para producir respuestas que su propia versión congelada puntúa alto.
- Tool calling y function calling: no disponible; la model card no lo menciona.
- Capacidades de agente y razonamiento multi-paso: no disponibles como característica declarada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo thinking, visión o audio: no disponibles; no se mencionan.

## Casos de uso

- Investigación sobre RL con auto-preferencia: replicar o analizar el pipeline de 340 pasos con evaluador congelado y constitución variable para estudiar dinámicas de reward hacking y deriva de política.
- Estudio de linajes de alineación: comparar computer-9 con los puntos intermedios 9c, 9d, 9e y las ejecuciones step180-240 para trazar la evolución de la política paso a paso.
- Evaluación de formatos de prompt no estándar: usar el protocolo de cabecera y turnos `**User:**` / `**Model C:**` como caso de prueba de robustez en pipelines que asumen plantillas de chat convencionales.
- Generación de diálogos sintéticos: producir conversaciones multi-turno en el formato del modelo para alimentar experimentos de simulación con `sundry-1` u otros simuladores de usuario.
- Baseline en estudios de alineación: emplear el modelo como referencia de una política ajustada por preferencia automática frente a modelos ajustados con RLHF humano.
- Reproducción de experimentos académicos: cargar los pesos bf16 en infraestructura de investigación para verificar las afirmaciones de la model card sobre el proceso de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 141 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y caché KV; requiere múltiples GPU.
- Cuantización a 8 bits: alrededor de 70 GB de pesos, viable en 2 GPU de 48 GB o en 4 GPU de 24 GB.
- Cuantización a 4 bits: alrededor de 35-40 GB de pesos, viable en una A100 80 GB o en dos RTX 4090 de 24 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB o clústeres multi-GPU para bf16; RTX 4090 en configuraciones cuantizadas multi-GPU.
- No cabe en una única GPU de consumo en bf16.
- Opciones de despliegue: llama.cpp y Ollama para cuantizaciones GGUF (requieren conversión previa, no publicada), vLLM o TGI para safetensors en bf16; el formato de prompt propio exige adaptar el tokenizador y las plantillas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| computer-9 (este) | 70,55B | no disponible | llama3.1 | Pesos safetensors bf16 en HF | Ajuste por auto-preferencia RL, formato propio |
| cosmicoptima/computer-7 | no disponible | no disponible | llama3.1 (según base) | HF | Modelo base del que deriva computer-9 |
| Llama 3.1 70B | 70,6B | 128K (según familia) | llama3.1 | HF, amplio ecosistema | Referencia de la familia; plantilla de chat estándar |
| Modelos 70B ajustados con RLHF humano | ~70B | variable | variable | variable | Señal de preferencia humana, no auto-referencial |

La comparación con Llama 3.1 70B es por familia y tamaño, no por rendimiento: no hay benchmarks publicados de computer-9 que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el ajuste con auto-preferencia puede amplificar sesgos presentes en el evaluador congelado.
- Riesgo de alucinación: no evaluado; no hay benchmarks que lo cuantifiquen.
- Limitaciones de contexto e idioma: no se declaran ni la ventana de contexto ni los idiomas soportados.
- Formato de prompt no estándar: requiere cabecera de documento y turnos `**User:**` / `**Model C:**`; no usa plantilla de chat, lo que complica la integración con frameworks convencionales.
- Licencia llama3.1: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue en producción.
- Señal de alineación auto-referencial: el modelo se optimizó para agradar a una copia congelada de sí mismo, no a usuarios humanos, con el riesgo de deriva y reward hacking que ello implica.
- Pipeline no declarado y solo 5 descargas: ecosistema mínimo, sin validación comunitaria ni herramientas de conversión publicadas.
- Fecha de creación futura en los metadatos (2026-09-10): tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicoptima/computer-run1-step340
- Modelo base: https://huggingface.co/cosmicoptima/computer-7
