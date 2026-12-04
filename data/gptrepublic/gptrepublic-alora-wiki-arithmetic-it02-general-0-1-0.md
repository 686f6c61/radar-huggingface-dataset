# GPTrepublic/GPTrepublic-aLoRA-Wiki-Arithmetic-IT02-General-0.1.0

## Resumen

GPTrepublic aLoRA · Wikipedia arithmetic · 0.1.0 es un adaptador PEFT de tipo Activated LoRA (aLoRA) desarrollado por GPTrepublic sobre dos modelos base propios: el modelo italiano `GPTrepublic-Instruct-IT-1.2B-0.2.0` y el modelo multilingüe congelado `GPTrepublic-General-Multilingual-IT02-0.1.0`. Se trata de un experimento de adaptación de dominio completo sobre texto enciclopédico de Wikipedia (snapshot FineWiki) en nueve idiomas, orientado a contenidos de aritmética y matemáticas elementales. El adaptador no se fusiona con la base: se activa en tiempo de inferencia mediante una cadena de invocación específica, lo que permite mantener intacto el comportamiento del modelo general.

El interés técnico del artefacto reside en su mecanismo de activación selectiva: el adaptador solo entra en juego a partir de la secuencia `<|im_start|>gptrepublic_arithmetic<|im_end|>`, construida con tokens ya existentes en el vocabulario. Esto lo convierte en un caso práctico de especialización modular sobre un modelo de 1.2B parámetros, con un coste de almacenamiento de solo 36,59 MB y 9,14 millones de parámetros entrenables. Es, por tanto, un ejemplo útil para estudiar aLoRA, gestión de caché híbrida y reconstrucción de padres congelados.

Conviene subrayar que el propio autor lo etiqueta como experimental y no apto para cualificación en producción: no certifica corrección aritmética, calidad conversacional ni soporte homogéneo entre idiomas. La licencia heredada es LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PEFT Activated LoRA (aLoRA) sobre base LFM2 (transformer con convolución recurrente híbrida) |
| Parámetros totales | 9.142.272 parámetros entrenables en el adaptador; base de 1.2B (no confirmado en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenamiento en FP32/BF16 según runtime registrado; no se documentan GGUF ni GPTQ) |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada del modelo base |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; librería peft |

## Arquitectura y entrenamiento

El adaptador es un Activated LoRA genuino sobre una arquitectura base LFM2, que combina atención con convolución recurrente. La particularidad del aLoRA es que los pesos del adaptador no se aplican de forma permanente: se activan a partir de la invocación `<|im_start|>gptrepublic_arithmetic<|im_end|>`, de modo que el modelo general opera sin modificaciones hasta ese punto. La reconstrucción del padre exige aplicar el General ordinario en CPU FP32 con fusión segura de PEFT y después convertir al dtype de runtime registrado; solo el especialista fue entrenado y el aLoRA nunca debe fusionarse.

El entrenamiento cubrió una época completa sobre el split de entrenamiento íntegro del dominio aritmético en nueve idiomas, con 117.573.642 tokens objetivo procesados y 11,132 horas de tiempo activo en una NVIDIA L4. No se emplearon respuestas generadas por profesor ni ejercicios aritméticos sintéticos; los artículos de validación y test quedaron retenidos. El paquete incluye `training-report.json` con pérdidas ponderadas por tokens por idioma, comparaciones con baseline, tiempos y comprobaciones de aislamiento de activación y de congelación del padre.

## Capacidades

- Generación de texto enciclopédico en nueve idiomas (it, en, ar, zh, fr, de, ja, ko, es) sobre temática aritmética y matemática elemental.
- Activación selectiva del especialista mediante cadena de invocación con tokens nativos del vocabulario.
- Coexistencia con el modelo general congelado: el comportamiento base se preserva fuera de la activación.
- Compatibilidad con el pipeline `text-generation` de Transformers y PEFT.
- Soporte de caché compartida antes de la activación, siempre que se use el mismo padre congelado y se preserve el estado de convolución recurrente de LFM2.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Experimentación académica con aLoRA: el paquete permite reproducir el flujo de activación selectiva y medir el aislamiento respecto al padre congelado, útil para investigar adaptación modular.
- Evaluación de especialización de dominio sobre Wikipedia: sirve para estudiar cómo un adaptador de 9,14M de parámetros modifica la generación en un dominio acotado sin tocar el modelo general.
- Docencia e ilustración de explicaciones matemáticas elementales: el adaptador está entrenado sobre artículos de aritmética y puede generar explicaciones de conceptos como fracciones o porcentajes en varios idiomas, con verificación humana obligatoria.
- Pruebas de reconstrucción de padres múltiples: el loader incluido con padres explícitos es un caso de referencia para pipelines que necesitan componer un adaptador sobre dos bases distintas.
- Investigación sobre caché híbrida: el test arquitectónico incluido (prefill completo más decodificación con caché de un token) sirve para validar implementaciones de caché con estado recurrente.
- Prototipado multilingüe controlado: permite comparar calidad de generación entre los nueve idiomas declarados antes de comprometerse con un modelo mayor.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de CI/CD, dado su carácter experimental y la ausencia de garantías de corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las pérdidas de validación y test no son porcentajes de respuestas correctas y que las respuestas cualitativas del notebook son inspecciones manuales, no una certificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el adaptador pesa 36,59 MB y se suma a la base de 1.2B, por lo que el grueso del consumo proviene del modelo padre.
- GPU de entrenamiento documentada: NVIDIA L4 (11,132 horas activas para 117,57M de tokens).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de base, una GPU consumer con suficiente VRAM para 1.2B en BF16 sería plausible, pero no está confirmado.
- Despliegue: Transformers + PEFT con el loader incluido (`modeling.py`, `data_io.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- `native_client_compatible: false`: el paquete no convierte el aLoRA a un LoRA GGUF ordinario ni modifica el catálogo del planner.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPTrepublic aLoRA Wiki-Arithmetic | 9,14M entrenables sobre base 1.2B | no disponible | LFM Open License v1.0 | Hugging Face (25 descargas) | Adaptador aLoRA experimental, requiere dos padres |
| GPTrepublic-General-Multilingual-IT02-0.1.0 | no disponible | no disponible | LFM Open License v1.0 | Hugging Face (padre) | Modelo general congelado sobre el que se compone |
| GPTrepublic-Instruct-IT-1.2B-0.2.0 | 1.2B (según nombre) | no disponible | LFM Open License v1.0 | Hugging Face (padre) | Base italiana instruct |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el autor declara explícitamente que no es una cualificación para producción.
- No certifica corrección aritmética; las pérdidas reportadas no equivalen a tasa de acierto.
- Soporte desigual entre los nueve idiomas declarados, según advierte el propio autor.
- No debe fusionarse nunca con la base; hacerlo rompe el mecanismo de activación.
- `AutoPeftModel.from_pretrained` estándar no reconstruye ambos padres: es obligatorio usar el loader incluido con padres explícitos.
- La caché compartida solo es válida antes de la activación y con el mismo padre congelado, preservando el estado de convolución recurrente de LFM2.
- La reutilización arbitraria de caché por sufijos en lote no está cualificada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero propios de un modelo de 1.2B entrenado sobre Wikipedia.
- Restricciones de licencia: LFM Open License v1.0, que puede limitar el uso comercial; el texto fuente de Wikipedia es CC BY-SA 4.0 / GFDL y requiere atribución.
- `native_client_compatible: false`: no hay conversión a GGUF ni ejecución en runtime nativo de GPTrepublic.

## Enlaces

- Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Arithmetic-IT02-General-0.1.0
- Modelo base italiano: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Modelo general multilingüe: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Licencia LFM Open License v1.0: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Licencia CC BY-SA 4.0 (texto fuente): https://creativecommons.org/licenses/by-sa/4.0/
