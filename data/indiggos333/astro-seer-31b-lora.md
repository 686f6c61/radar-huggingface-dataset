# indiggos333/astro-seer-31b-lora

## Resumen

Astro-Seer 31B LoRA es un adaptador LoRA (PEFT) publicado por el usuario indiggos333 (Dana Pan / Indigos) sobre el modelo base google/gemma-4-31B-it. Convierte al modelo base en un interpretador astrológico especializado en la tradición humanista y psicológica (Dane Rudhyar, Carl Jung, Alan Leo), con una capa clásica de fondo (Ptolomeo, Valens, Firmico).

El adaptador está entrenado para interpretaciones natales, de tránsitos y de sinastría en registro psicológico y no fatalista: el modelo devuelve agencia al consultante en lugar de emitir sentencias. Soporta inglés, francés y rumano de forma nativa, no traducida.

Es relevante como ejemplo de especialización vertical con LoRA de rango bajo (r=32, alpha=64) sobre un modelo de 31B parámetros, publicando únicamente el adaptador (repo de 1,0 GB) en lugar de pesos completos, lo que simplifica el despliegue y la distribución. El modelo base google/gemma-4-31B-it no está descrito con detalle en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-4-31B-it; arquitectura del base no disponible |
| Parámetros totales | 31B (modelo base); parámetros del adaptador no disponibles (r=32, alpha=64) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor indica que el adaptador se fusiona con merge_and_unload para conversión a GGUF) |
| Idiomas soportados | Inglés (en), francés (fr), rumano (ro) |
| Licencia | Gemma (heredada del modelo base); pesos del adaptador liberados abiertamente para investigación, portafolio y uso comunitario |
| Formato de pesos | Safetensors (PEFT/LoRA); plantilla de chat incluida en el repo |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64, entrenado mediante SFT sobre google/gemma-4-31B-it con la herramienta AdaptionLabs AutoScientist (run `fe6cf04c`). La arquitectura subyacente es la del modelo base Gemma 4 de 31B parámetros en variante instruct (it), cuya configuración interna (tipo de atención, capas, contexto) no está detallada en la información disponible.

El corpus de entrenamiento es trilingüe (en, fr, ro) y fue creado y curado manualmente por el autor, compuesto por interpretaciones astrológicas en la tradición Rudhyar/Jung. El autor especifica que no se usó texto raspado de foros. La evaluación incluyó una win-rate del 61,3 % en plataforma (que el propio autor considera ruido) y un examen manual de 5 prompts (natal en inglés, francés, rumano, timing electoral y rechazo del fatalismo) con resultado 5/5. Además, el entrenamiento incluyó de forma explícita un componente anti-fatalista para evitar el lenguaje de predicción determinista.

## Capacidades

- Generación de texto conversacional en inglés, francés y rumano.
- Interpretación de cartas natales, tránsitos y sinastría en registro humanista y psicológico.
- Enfoque simbólico y de ciclo vital (Rudhyar/Jung), con base clásica (Ptolomeo, Valens, Firmico).
- Rechazo entrenado de marcos fatalistas ("los astros obligan") y devolución de agencia al consultante.
- Plantilla de chat incluida en el repositorio para uso directo.
- Compatibilidad con flujo estándar Transformers + PEFT y con fusión de pesos (merge_and_unload) para conversión a GGUF.
- Tool calling, agentes, visión, audio y modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Consulta astrológica conversacional multilingüe: el adaptador puede atender consultas en inglés, francés y rumano de forma nativa, sin traducción intermedia, manteniendo el registro psicológico del corpus de entrenamiento.
- Lectura de carta natal con enfoque de desarrollo personal: el modelo produce interpretaciones centradas en ciclos y símbolos, orientadas a la reflexión del consultante en lugar de diagnósticos cerrados.
- Análisis de tránsitos y planificación temporal no determinista: útil para contextos de coaching o acompañamiento donde se busca reflexión sobre etapas vitales, respetando la restricción anti-fatalista entrenada.
- Sinastría de parejas en contexto de counseling: el modelo puede integrarse en flujos de acompañamiento psicológico como material simbólico de conversación, con supervisión humana.
- Integración en portales y aplicaciones de astrología: el autor ofrece como evidencia en vivo cosmic-astrology-portal-six.vercel.app/ai-astrologer, demostrando el uso en un producto web conversacional.
- Despliegue ligero sobre el modelo base en infraestructura propia: al ser un adaptador LoRA de 1,0 GB, se puede servir el Gemma 4 31B-it ya alojado y cargar el adaptador por encima, sin duplicar pesos.
- Investigación sobre especialización vertical con LoRA: el run, la configuración (r=32, alpha=64) y el examen de 5 prompts documentados sirven como referencia metodológica para adaptaciones de dominio en modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente:

| Evaluación | Resultado | Nota del autor |
|---|---|---|
| Win-rate en plataforma | 61,3 % | Considerado ruido por el autor |
| Examen manual de 5 prompts (EN natal / FR / RO / timing electoral / rechazo anti-fatalista) | 5/5 | Considerado el criterio de calidad real |

## Requisitos de hardware

- VRAM estimada para el modelo base Gemma 4 31B-it: no disponible en la información proporcionada; como referencia general para un modelo de 31B, la inferencia en bf16 requiere aproximadamente 62 GB de VRAM, y en cuantizaciones de 4 bits del orden de 18-20 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, cabría esperar A100 80GB o H100 para bf16; verificar con pruebas propias.
- GPU de consumo: no confirmado; el adaptador se puede fusionar y convertir a GGUF, lo que abriría la puerta a llama.cpp, pero no hay cifras publicadas.
- Opciones de despliegue: Transformers + PEFT (flujo documentado en la model card), merge_and_unload para conversión a GGUF y despliegue local. vLLM, Ollama y TGI: no mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la información disponible (adaptadores LoRA equivalentes de astrología sobre modelos de 31B no aparecen referenciados). Se deja constancia de que el base google/gemma-4-31B-it es el punto de partida y el adaptador no modifica la arquitectura, por lo que el coste de inferencia es el del modelo base más un sobrecoste mínimo del adaptador.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Astro-Seer 31B LoRA | 31B (base) + LoRA r=32 | No disponible | Gemma | Hugging Face, repo de 1,0 GB, sin GGUF publicado |
| google/gemma-4-31B-it | 31B | No disponible | Gemma | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: el corpus es autoría de un único mantenedor, por lo que el estilo y las interpretaciones reflejan su enfoque Rudhyar/Jung; puede haber sesgo de dominio y de registro.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar datos astrológicos, efemérides o referencias históricas; no se han publicado evaluaciones de fidelidad factual.
- Restricción de dominio: el autor indica explícitamente que el modelo no sirve para consejo médico, legal o financiero, ni para adivinación o predicción fatalista.
- Contexto: la longitud de contexto del base no está confirmada en la información disponible; para conversaciones multi-turno largas conviene verificar el límite real.
- Licencia: hereda la licencia Gemma del modelo base; el uso comercial está sujeto a los términos de dicha licencia, aunque el autor libera los pesos del adaptador para investigación, portafolio y uso comunitario.
- Madurez: 39 descargas y 1 like en el momento de la consulta; repo creado y actualizado el 21 de diciembre de 2026, sin historial de versiones ni pruebas externas.
- Idiomas: solo en, fr y ro; no hay soporte documentado de español, lo que limita su uso directo en mercados hispanohablantes sin una nueva adaptación.
- Producción: no hay datos de latencia, throughput ni resultados de benchmarks estándar; el 61,3 % de win-rate lo descarta el propio autor como señal fiable.

## Enlaces

- Hugging Face: https://huggingface.co/indiggos333/astro-seer-31b-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Demo en vivo: https://cosmic-astrology-portal-six.vercel.app/ai-astrologer
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
