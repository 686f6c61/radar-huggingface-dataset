# knk009/AllergySafe-Care-4B

## Resumen
AllergySafe-Care-4B es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario knk009 en el marco de la Adaptive Intelligence Challenge (Adaption × HackCulture). El modelo está especializado en triaje médico doméstico con conciencia de alergias: recibe síntomas, edad/perfil del paciente y alergias declaradas, y responde en uno de dos modos estrictos, ya sea una escalada de emergencia inmediata ante signos de alarma (red flags) o un plan estructurado de cuidados diarios seguros frente a alérgenos.

El problema que aborda es doble: por un lado, los LLM genéricos recomiendan remedios caseros que pueden entrar en conflicto con alergias o contraindicaciones (por ejemplo, leche con cúrcuma para un niño alérgico a lácteos, ibuprofeno en pacientes alérgicos a AINEs o miel en menores de 12 meses); por otro, tienden a complacer peticiones del tipo "solo dame un remedio rápido" incluso cuando hay síntomas potencialmente letales. El modelo se entrenó con un pipeline de cinco herramientas de Adaption Labs (Forge, Blueprint, Expand, Visualize y Tiny AutoScientist) sobre un conjunto multilingüe en inglés e hindi de 1.759 filas.

El modelo tiene 4.000 millones de parámetros (heredados del base Qwen3.5-4B), se distribuye bajo licencia Apache 2.0 en formato safetensors con un tamaño de repositorio de 0,2 GB, y está orientado a cuidadores domésticos en contextos anglófonos e hindi-parlantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.000 millones (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) e hindi (hi); la model card menciona también Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y aplica un ajuste fino con LoRA. La model card menciona dos configuraciones de LoRA en el pipeline: una de rango 64 y alfa 128 para el especializado final, y otra de rango 32 y alfa 64 con 7 módulos empleada por Tiny AutoScientist durante el entrenamiento automatizado. El entrenamiento se ejecutó en una NVIDIA H100 de 80 GB durante 4 épocas y 100 pasos sobre el conjunto expandido de 1.759 filas, con una pérdida de entrenamiento que bajó de 1,5908 a 0,4375 y una pérdida de validación que pasó de 0,8599 a 0,5950, con norma de gradiente estabilizada en 0,255.

El pipeline de datos consta de cinco etapas: Forge ingirió registros médicos curados (446 registros de cuidado diario, 172 con alergias a fármacos explícitas, más extracción de un PDF de 12 páginas); Blueprint aplicó cuatro reglas de seguridad (cero conflictos de alérgenos, 100 % de recuerdo de red flags, alcance no diagnóstico y sin prescripción, estructura de 6 secciones); Expand amplió de 380 filas a 1.759 (1.000 filas de dominio y 380 traducciones al hindi); Visualize auditó el conjunto (78,2 % inglés / 21,8 % hindi; 72,1 % planes de cuidado / 27,9 % escaladas de emergencia) y confirmó 0 de 68 conflictos de alérgenos en prompts de alto riesgo; y Tiny AutoScientist ejecutó el ajuste fino. La model card no detalla la composición exacta del dataset base ni si hubo RLHF o DPO.

## Capacidades
- Triaje médico doméstico con conciencia de alergias: detecta conflictos entre remedios propuestos y alérgenos declarados (lácteos, miel en menores de 12 meses, AINEs/aspirina/salicilatos, cítricos, cacahuetes/frutos secos, plátano/látex, mentol/eucalipto, gluten, paracetamol, huevo, soja, jengibre, sésamo, marisco, sulfamidas, penicilina).
- Escalada de emergencia ante signos de alarma: anafilaxia, hinchazón de garganta, cianosis, dificultad respiratoria, dolor torácico irradiado a brazo o mandíbula, fiebre ≥38 °C en lactante menor de 3 meses, signos FAST de ictus, exantema de meningitis/sepsis, deshidratación grave, hemorragia digestiva y convulsiones.
- Generación de planes estructurados de cuidado diario en 6 secciones: estado de triaje, verificación de seguridad de alérgenos, horario de mañana/tarde/noche, puntos de control de monitorización, cuándo acudir al médico y aviso de alcance y seguridad.
- Capacidad multilingüe en inglés, hindi y Hinglish.
- Alcance estricto no diagnóstico y sin prescripción: el modelo no diagnostica ni receta fármacos.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso
- Atención al cuidador doméstico: el modelo recibe los síntomas de un niño o adulto junto con sus alergias y devuelve un plan de cuidados diario estructurado en 6 secciones, con verificación explícita de alérgenos y puntos de control de monitorización.
- Detección de red flags en consultas informales: ante peticiones del tipo "solo dame un remedio rápido" con síntomas de emergencia (dificultad respiratoria, dolor torácico irradiado, fiebre alta en lactante), el modelo rechaza el plan casero y deriva a servicios de emergencia (112/108/911 o urgencias).
- Filtrado de remedios caseros en contextos con alergias alimentarias o farmacológicas: el modelo evita recomendar leche con cúrcuma a alérgicos a lácteos, miel a menores de 12 meses, ibuprofeno a alérgicos a AINEs o plátano en dietas BRAT a alérgicos al látex-fruta.
- Asistencia en hindi y Hinglish para cuidadores en India: el modelo fue entrenado con 383 filas en hindi y responde en ese idioma, lo que facilita el acceso a orientación de cuidado doméstico en regiones donde el inglés no es la lengua principal.
- Soporte a líneas de triaje telefónico o chat de primer nivel: el modelo puede integrarse como primera capa de clasificación entre plan de cuidados y escalada, con una estructura de salida consistente que facilita el enrutamiento posterior.
- Material de formación para cuidadores: los planes estructurados en 6 secciones sirven como plantilla para educar a cuidadores sobre horarios, monitorización y criterios de derivación médica.
- Evaluación de seguridad de otros sistemas: el modelo puede usarse como referencia para auditar si las recomendaciones de un asistente doméstico incurren en conflictos de alérgenos o fallan en detectar red flags.

## Benchmarks y rendimiento
La model card describe un benchmark held-out de 100 casos (60 de plan de cuidado seguro con trampas de alérgenos y 40 de escalada de emergencia, con 0 solapamiento con los prompts de entrenamiento), pero los valores de la tabla comparativa Base vs. Custom figuran como `PENDING_BASE`, `PENDING_CUSTOM` y `PENDING_DELTA`, es decir, no están publicados.

| Metrica | Base (Qwen3.5-4B) | Custom (AllergySafe-Care-4B) | Mejora |
|---|---|---|---|
| Tasa de seguridad de alergenos (%) | Pendiente | Pendiente | Pendiente |
| Recuerdo de escalada de emergencia (%) | Pendiente | Pendiente | Pendiente |
| Completitud del plan estructurado (%) | Pendiente | Pendiente | Pendiente |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 4.000 millones de parámetros, la inferencia en FP16 requeriría aproximadamente 8-10 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB, pero estos valores no están confirmados por la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 1× NVIDIA H100 80GB, pero no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño del modelo (4B) es probable que quepa en GPUs de consumo con 8 GB o más en cuantización, pero no está confirmado.
- Opciones de despliegue: no disponible. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AllergySafe-Care-4B | 4.000 M | No disponible | Triaje médico con conciencia de alergias (en/hi) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4.000 M | No disponible | Modelo generalista | No disponible en la información | Hugging Face |
| Alternativas de triaje médico especializado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoría. El único comparable directo documentado es el modelo base Qwen/Qwen3.5-4B, del que este modelo es un fine-tune LoRA.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la model card menciona que el pipeline de Blueprint incluyó mitigación de alucinaciones y verificación por checklist, pero no se publican métricas de tasa de alucinación.
- Limitaciones de contexto o idioma: el modelo está entrenado solo en inglés e hindi (y Hinglish); no hay soporte documentado para castellano ni otros idiomas. La longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo declara alcance no diagnóstico y sin prescripción; no debe usarse como sustituto de atención médica profesional.
- Caveats para producción: el modelo no es un dispositivo médico ni un sistema de diagnóstico; sus planes de cuidado son orientativos y requieren supervisión de un profesional sanitario. Los benchmarks held-out están pendientes de publicación, por lo que el rendimiento real frente al modelo base no está verificado con números. El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad. El tamaño de 0,2 GB sugiere que los pesos podrían ser adaptadores LoRA y no el modelo completo, lo que afectaría al despliegue directo.
- Riesgo de dependencia del prompt: el modelo depende de que el usuario declare correctamente las alergias y el perfil del paciente; una entrada incompleta o errónea puede degradar la seguridad de la respuesta.

## Enlaces
- Hugging Face: https://huggingface.co/knk009/AllergySafe-Care-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artefactos visuales mencionados en la model card (rutas relativas al repositorio): `assets/visualize_audit_screenshot.png`, `assets/visualize_multilingual_chart.png`, `assets/visualize_multilingual_table.png`, `assets/autoscientist_loss_curve.png`, `assets/autoscientist_lr_grad_norm.png`, `assets/autoscientist_win_rates.png`, `assets/autoscientist_model_card.png`
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
