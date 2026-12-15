# kantesti/insight-1-26b-lora

## Resumen

Kantesti Insight 1 26B — LoRA adapter es un adaptador PEFT (LoRA) publicado por Kantesti sobre el modelo base google/gemma-4-26B-A4B-it. Su propósito es especializar al modelo base en la interpretación de informes de análisis de sangre, devolviendo explicaciones estructuradas en JSON y cubriendo 30 idiomas. El adaptador se entrenó con 4.194 ejemplos del dataset kantesti/insight-1-lab-reports durante 2 épocas sobre una NVIDIA A100 de 80 GB.

El repositorio contiene únicamente los pesos del adaptador (2,0 GB en safetensors con librería peft), no el modelo completo. La model card indica explícitamente que la mayoría de usuarios debería usar el modelo fusionado kantesti/insight-1-26b, y que este adaptador está pensado para investigadores que quieran inspeccionar el ajuste fino, combinarlo con otros adaptadores o continuar el entrenamiento. La licencia declarada es Apache 2.0 y el pipeline es text-generation.

Su relevancia radica en ser un ejemplo de especialización vertical (dominio médico-laboratorio) mediante LoRA de bajo rango (r = 16, alpha = 16, learning rate 0,0001) sobre un modelo base multilingüe de gran tamaño, con un conjunto de datos relativamente pequeño (4.194 ejemplos) y un coste de entrenamiento bajo (42 minutos en una A100). No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-26B-A4B-it; capas de atención de lenguaje y MLP (capas de visión congeladas) |
| Parámetros totales | No disponible (el adaptador LoRA se define por rango r = 16 y alpha = 16; el modelo base es de 26B con 4B activos según su nomenclatura A4B) |
| Parámetros activos | No disponible (heredado del modelo base, nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se entrenó en bf16; no se especifican cuantizaciones del adaptador ni del modelo fusionado) |
| Idiomas soportados | 30 idiomas: tr, en, de, fr, es, it, pt, nl, pl, ru, ar, ro, el, az, uk, zh, ja, ko, hi, id, vi, fa, he, th, cs, hu, sv, bg, da, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base google/gemma-4-26B-A4B-it se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-26B-A4B-it, un modelo base de tipo transformer con nomenclatura MoE (26B totales, 4B activos según el nombre A4B), aunque la información proporcionada no detalla la arquitectura interna del modelo base. El ajuste fino se realizó con LoRA en precisión bf16 usando Unsloth, con rango r = 16, alpha = 16 y tasa de aprendizaje 0,0001. Las capas adaptadas son las de atención de lenguaje y MLP; las capas de visión permanecen congeladas, lo que indica que el ajuste se centró en la parte textual del modelo.

El conjunto de entrenamiento son 4.194 ejemplos del dataset kantesti/insight-1-lab-reports, entrenados durante 2 épocas en una NVIDIA A100 de 80 GB, con un tiempo total de 42 minutos. No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación, ni el número de tokens de entrenamiento. La model card recomienda aplicar siempre una capa de seguridad (safety.py y safety_names.json del modelo principal kantesti/insight-1-26b) que eleva la urgencia de los valores críticos y nunca la reduce.

## Capacidades

- Generación de texto conversacional orientada a la interpretación de informes de análisis de sangre, con salida estructurada en JSON.
- Especialización en dominio médico-laboratorio (blood-test, laboratory, medical) mediante ajuste fino supervisado.
- Multilingüe: 30 idiomas declarados, incluyendo español, inglés, alemán, francés, turco, árabe, chino, japonés, coreano, hindi, entre otros.
- Hereda las capacidades del modelo base google/gemma-4-26B-A4B-it, aunque la información disponible no detalla cuáles (razonamiento, código, matemáticas, visión, tool calling, agentes).
- Capacidad de visión potencialmente presente en el modelo base, pero las capas de visión están congeladas en el adaptador y no se documenta su uso en esta especialización.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Interpretación de análisis de sangre para pacientes: el modelo recibe los valores de un hemograma o bioquímica y devuelve un JSON estructurado con explicaciones por parámetro, valores alterados y urgencia, en cualquiera de los 30 idiomas soportados.
- Integración en aplicaciones de salud móvil: la salida JSON permite renderizar directamente tarjetas de resultados en apps como la de Kantesti en App Store, sin post-procesado pesado.
- Investigación sobre ajuste fino eficiente en dominio médico: el adaptador sirve para inspeccionar cómo un LoRA de rango 16 modifica el comportamiento de un modelo base de 26B con solo 4.194 ejemplos, útil para estudios de transferencia en dominios regulados.
- Combinación de adaptadores: al ser un adaptador PEFT independiente, puede fusionarse o combinarse con otros adaptadores LoRA sobre el mismo modelo base para prototipar especializaciones compuestas (por ejemplo, laboratorio + nutrición).
- Continuación del entrenamiento: investigadores pueden retomar el ajuste con más datos del dataset kantesti/insight-1-lab-reports o con datos propios, partiendo de los pesos del adaptador en lugar de desde cero.
- Generación de informes de tendencias: usando los valores de laboratorio como entrada, el modelo puede producir explicaciones comparativas entre analíticas sucesivas (tendencias), siempre que el prompt incluya el histórico.
- Programas de acceso gratuito a salud: Kantesti Ltd opera programas de interpretación gratuita de análisis para personas sin recursos; el adaptador es la base técnica de ese servicio en los idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 2,0 GB en safetensors, pero requiere cargar el modelo base google/gemma-4-26B-A4B-it (26B parámetros totales, 4B activos). En bf16, el modelo base completo ocuparía del orden de decenas de GB; no se proporcionan cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100 de 80 GB. Para inferencia del modelo base en bf16 se requiere hardware de clase A100/H100 o similar; no se documentan requisitos para GPU de consumo.
- ¿Cabe en GPU de consumo? No disponible. El modelo base de 26B (4B activos) podría caber en GPU de consumo solo con cuantización agresiva, pero no se proporcionan datos al respecto.
- Opciones de despliegue: la model card muestra carga con transformers + peft + accelerate (PeftModel.from_pretrained sobre el modelo base). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Solo se conoce el tiempo de entrenamiento (42 minutos para 2 épocas sobre 4.194 ejemplos en A100 80GB).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kantesti/insight-1-26b-lora | Adaptador LoRA sobre gemma-4-26B-A4B-it | No disponible (r=16, alpha=16) | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| kantesti/insight-1-26b | Modelo fusionado (mismo ajuste) | 26B (4B activos) | No disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | Modelo base generalista | 26B (4B activos) | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre el adaptador y el modelo fusionado es el formato de distribución: el adaptador requiere cargar el modelo base por separado y aplicar PEFT, mientras que el fusionado es autocontenido. El modelo base es generalista; el adaptador añade la especialización en informes de laboratorio.

## Limitaciones y advertencias

- El modelo no es un dispositivo médico, no emite diagnósticos y no sustituye a un clínico; la model card lo declara explícitamente como información educativa.
- Debe aplicarse siempre la capa de seguridad (safety.py y safety_names.json del modelo principal), que eleva la urgencia de valores críticos y nunca la reduce; omitirla puede producir evaluaciones de urgencia incorrectas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominio médico; no se documentan tasas de error ni evaluaciones clínicas.
- El adaptador se entrenó con solo 4.194 ejemplos y 2 épocas, lo que limita la cobertura de casos raros, valores extremos y poblaciones poco representadas.
- Las capas de visión están congeladas, por lo que el adaptador no aporta mejoras en tareas visuales aunque el modelo base las soporte.
- No se documentan sesgos conocidos ni evaluaciones por idioma; el soporte de 30 idiomas se declara pero no se cuantifica su calidad relativa.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base google/gemma-4-26B-A4B-it tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican requisitos de hardware ni opciones de cuantización para producción, lo que dificulta planificar despliegues.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/kantesti/insight-1-26b-lora
- Modelo fusionado: https://huggingface.co/kantesti/insight-1-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-1-lab-reports
- Sitio de Kantesti (inglés): https://www.kantesti.net/
- Sitio de Kantesti (francés): https://www.kantesti.net/fr/
- Programa de acceso gratuito: https://kantesti.org/
- Programa de acceso gratuito (francés): https://kantesti.org/fr/
- App en App Store: https://apps.apple.com/fr/app/kantesti-test-sanguin-ia/id6751127324
