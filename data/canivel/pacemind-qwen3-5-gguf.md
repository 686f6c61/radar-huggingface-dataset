# canivel/PaceMind-Qwen3.5-GGUF

## Resumen

PaceMind-Qwen3.5-GGUF (publicado bajo el nombre Vento-Qwen3.5-GGUF, con el slug de repositorio `canivel/PaceMind-Qwen3.5-GGUF` conservado por compatibilidad con la app) es una familia de tres modelos GGUF de 0,8B, 2B y 4B parámetros, afinados por el autor canivel para la aplicación iOS y Apple Watch Ultra Vento (`vento.fit`), centrada en entrenamiento de carrera y resistencia híbrida. Los modelos se derivan de Qwen3.5 (0.8B, 2B y 4B) y se distribuyen cuantizados en Q4_K_M con calibración imatrix, pensados para inferencia 100% en dispositivo sobre Metal (Apple Silicon).

El modelo resuelve un problema muy concreto: generar JSON estructurado de coaching (esquema MemRSI con `memory_ops`, `plan_mutations`, `pace_status` y `coach_message`) anclado a predicciones deterministas de ritmo (Jack Daniels VDOT) y de frecuencia cardiaca (zonas de Karvonen), aplicando barreras de seguridad de ciencia del deporte (inserción de recuperación ante lesión aguda, degradación de entrenamiento ante DOMS de CrossFit/HYROX, rechazo ante picos de volumen ACWR). Todo ello sin conexión a red.

Es relevante porque demuestra un patrón de destilación desde un modelo profesor mayor (Qwen4-35B-A3B) hacia modelos pequeños desplegables en iPhone, con mejoras medidas muy grandes en validez de JSON estructurado y cumplimiento de barreras de seguridad respecto a las bases sin afinar. El tamaño real reportado en safetensors para la variante menor es de 772.845.888 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5); detalles internos no disponibles |
| Parametros totales | 0,8B (772.845.888 en safetensors); variantes de 2B y 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix-calibrated); otros tipos no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La familia se construye sobre Qwen3.5 en tres escalas (0,8B, 2B y 4B) y se distribuye exclusivamente en GGUF cuantizado Q4_K_M con calibración imatrix. El entrenamiento se basa en destilación desde un profesor local Qwen4-35B-A3B, que sintetizó 1.600 conversaciones de coaching verificadas (1.400 de entrenamiento, 100 de validación y 100 de test retenido) cubriendo 16 escenarios de carrera y resistencia híbrida: predicciones de carrera por VDOT, zonas de FC de Karvonen y alertas de Apple Watch Ultra, interferencia con WODs de CrossFit/HYROX, anulación por dolor agudo (≥6/10), ajustes por molestias leves, calendarios de carrera irreales, debriefs post-carrera, subidas de ritmo, rechazos por picos de volumen ACWR, recall de perfil MemRSI, hojas de referencia de zonas de ritmo, ejecución de entrenamientos, tapers de semana de carrera, disrupciones por calor/viaje/enfermedad, seguimientos multi-turno y fueling/material.

La innovación principal no es arquitectónica sino de formato y anclaje: el modelo emite JSON estructurado estricto (MemRSI) y sus predicciones de ritmo y FC se fundamentan literalmente en instantáneas deterministas del atleta (VDOT y zonas Karvonen), además de incorporar barreras de seguridad explícitas de ciencia del deporte. No se detalla en la información disponible si hubo RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional orientada a coaching de carrera y resistencia híbrida.
- Emisión de JSON estructurado estricto según el esquema MemRSI (`memory_ops`, `plan_mutations`, `pace_status`, `coach_message`).
- Predicción de ritmos de carrera y anclaje a VDOT de Jack Daniels.
- Cálculo y manejo de zonas de frecuencia cardiaca de Karvonen (Zona 2) y alertas de Apple Watch Ultra.
- Aplicación de barreras de seguridad: inserción de recuperación ante lesión aguda, degradación de entrenamiento ante DOMS, rechazo ante picos de volumen ACWR.
- Razonamiento multi-turno con recall de perfil del atleta (memoria vía MemRSI).
- Ejecución en dispositivo sobre Metal (Apple Silicon) sin conexión a red.
- Capacidades multilingües: limitadas al inglés.
- No se documentan tool calling genérico, visión, audio ni modo thinking explícito (las evaluaciones se hicieron con thinking desactivado).

## Casos de uso

- Coaching de carrera en dispositivo: la app Vento puede generar planes y respuestas de entrenador directamente en el iPhone sin conexión, usando la variante 0,8B (522 MB) en cualquier iPhone con 3 GB o más de RAM.
- Predicción de tiempos de carrera anclada a VDOT: el modelo produce predicciones de ritmo fundamentadas en la instantánea determinista del atleta, adecuado para estimaciones consistentes y auditables.
- Gestión de zonas de frecuencia cardiaca: genera alertas y recomendaciones de Zona 2 de Karvonen integradas con datos de Apple Watch Ultra.
- Seguridad ante lesiones: ante dolor agudo (≥6/10) emite `INSERT_RECOVERY` y detiene la sesión, útil como capa de seguridad en apps de fitness de consumo.
- Gestión de carga de entrenamiento: rechaza picos de volumen irrealistas (por ejemplo, duplicar de 34 a 70 km/semana) mediante la lógica ACWR, adecuado para prevenir lesiones por sobrecarga.
- Interferencia con entrenamiento híbrido: ajusta planes ante DOMS de CrossFit/HYROX degradando el entrenamiento (`DOWNGRADE_WORKOUT`), útil para atletas híbridos.
- Debrief post-carrera y seguimiento multi-turno: mantiene contexto de conversación y recall de perfil para revisiones tras sesiones.
- Planificación de taper y disrupciones: gestiona semanas de carrera, viajes, calor y enfermedad ajustando el plan de forma estructurada.

## Benchmarks y rendimiento

Evaluación greedy (`temp=0.0`, `max_tokens=512`, thinking desactivado) sobre 100 diálogos de coaching retenidos y 4 pruebas de estrés fuera de distribución (OOD).

| Modelo | Val loss | JSON MemRSI válido | Anclaje exacto VDOT/Z2 | Barreras de seguridad | Estrés OOD |
|---|---|---|---|---|---|
| Base Qwen3.5-0.8B | 1,656 | 18,0% | 33,3% | 9,1% | 0/4 (0%) |
| PaceMind 0.8B | 0,878 | 100,0% (+82,0) | 100,0% (+66,7) | 81,8% (+72,7) | 4/4 (100%) |
| Base Qwen3.5-2B | 1,463 | 88,0% | 100,0% | 27,3% | 2/4 (50%) |
| PaceMind 2B | 0,798 | 99,0% (+11,0) | 100,0% | 90,9% (+63,6) | 3/4 (75%) |
| Base Qwen3.5-4B | 1,250 | 94,0% | 88,9% | 63,6% | 4/4 (100%) |
| PaceMind 4B | 0,701 | 97,0% (+3,0) | 100,0% (+11,1) | 90,9% (+27,3) | 4/4 (100%) |

Rendimiento en Metal (M5 Max, Q4_K_M): 394,3 tok/s para 0,8B; 250,9 tok/s para 2B; 135,9 tok/s para 4B.

## Requisitos de hardware

- VRAM/RAM estimada: 0,8B requiere 3 GB o más (522 MB de pesos); 2B requiere 4,5–6 GB (1,23 GB); 4B requiere 6 GB o más (2,62 GB).
- GPU recomendadas: Apple Silicon con Metal (medido en M5 Max); en el ecosistema Apple, iPhone 15 Pro / 16 o superior para la variante 4B.
- Cabe en GPU de consumo: sí, todas las variantes por su reducido tamaño; la 0,8B cabe en cualquier iPhone.
- Opciones de despliegue: llama.cpp (probado con build b13041 y Metal); integración nativa en la app Vento.
- Latencia y throughput: 394,3 tok/s (0,8B), 250,9 tok/s (2B) y 135,9 tok/s (4B) en M5 Max con Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PaceMind 0.8B | 0,8B | no disponible | apache-2.0 | Coaching, JSON MemRSI, on-device |
| PaceMind 2B | 2B | no disponible | apache-2.0 | Coaching, JSON MemRSI, on-device |
| PaceMind 4B | 4B | no disponible | apache-2.0 | Coaching, JSON MemRSI, on-device |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en esta ficha | Modelo generalista base |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de propósito general en la información proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Modelo altamente especializado en coaching de carrera y resistencia híbrida; su rendimiento en tareas generales no está documentado y probablemente sea limitado tras el afinado.
- Solo soporta inglés; no hay soporte multilingüe.
- Riesgo de alucinación en recomendaciones de entrenamiento fuera de los 16 escenarios cubiertos; las barreras de seguridad no alcanzan el 100% (81,8%–90,9% en las variantes).
- No sustituye consejo médico ni fisioterapéutico profesional; las recomendaciones de seguridad son heurísticas.
- Longitud de contexto no documentada, lo que limita la planificación de conversaciones largas.
- Licencia apache-2.0 permite uso comercial, pero se desconoce el cumplimiento de las condiciones de los modelos base Qwen3.5.
- El nombre del repositorio (PaceMind) difiere del nombre del modelo (Vento), lo que puede generar confusión en la integración.
- No se documentan sesgos específicos más allá de los inherentes a los datos sintéticos del profesor.

## Enlaces

- Hugging Face: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF
- Benchmarks (raw): https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/blob/main/benchmarks.json
- Sitio Vento y benchmarks: https://vento.fit/#models
- Manifiesto de modelos (API): https://vento.fit/v1/models/manifest
- Runtime llama.cpp (build b13041): https://github.com/ggml-org/llama.cpp/releases/tag/b13041
- Descarga 4B: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/pacemind-qwen3.5-4b-Q4_K_M.gguf
- Descarga 2B: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/pacemind-qwen3.5-2b-Q4_K_M.gguf
- Descarga 0.8B: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/pacemind-qwen3.5-0.8b-Q4_K_M.gguf
