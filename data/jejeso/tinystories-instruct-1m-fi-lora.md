# jejeso/TinyStories-Instruct-1M-FI-LoRA

## Resumen

TinyStories-Instruct-1M-FI-LoRA es un adaptador LoRA publicado por el usuario jejeso sobre el modelo base roneneldan/TinyStories-Instruct-1M (familia GPT-Neo de Ronen Eldan y Yuanzhi Li, diseño de tamaño reducido orientado a narrativa simple). El adaptador afina el modelo base para generar texto instructivo en finés (código de idioma `fi`), a partir de datos completamente sintéticos del conjunto jejeso/suomi-synth-instruct-250k.

El proyecto destaca por el procedimiento de entrenamiento inusual: el LoRA (r=16, alpha=32) se ha entrenado en NumPy puro, sin PyTorch, durante 103,3 minutos en el CPU de un teléfono, sobre 24.500 ejemplos y una sola época. La pérdida de validación descendió de 11,5522 a 3,7831. Es, por tanto, un experimento de viabilidad más que un modelo listo para producción, y el propio autor advierte de que la calidad del finés es limitada.

Su relevancia ahora es metodológica: demuestra que es posible aplicar PEFT sobre un transformer pequeño con herramientas mínimas y presupuesto de cómputo casi nulo, lo que resulta útil para investigar replicabilidad, entrenamiento en dispositivos restringidos y datos sintéticos multilingües.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer causal, familia TinyStories) con adaptador LoRA |
| Parametros totales | no disponible (heredados del modelo base; el adaptador LoRA r=16 / alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (`fi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

Detalles adicionales del adaptador: módulos objetivo `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc` y `c_proj`; rango r=16; alpha=32; librería `peft`; tamaño del repositorio 0,0 GB; 26 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El adaptador se monta sobre roneneldan/TinyStories-Instruct-1M, un modelo GPT-Neo de escala muy reducida entrenado originalmente con historias sintéticas en inglés para estudiar el aprendizaje lingüístico en modelos pequeños. El LoRA se aplica a las proyecciones de atención y de las capas feed-forward del bloque transformer, con rango 16 y alpha 32, sin modificar los pesos base.

El entrenamiento se realizó en NumPy puro (sin PyTorch) sobre 24.500 ejemplos del dataset jejeso/suomi-synth-instruct-250k, durante 1 época, con una pérdida de validación que pasó de 11,5522 a 3,7831 en 103,3 minutos sobre la CPU de un teléfono móvil. Los datos son 100 % sintéticos, lo que implica un techo claro de calidad y cobertura lingüística. El autor publica además una versión con los pesos fusionados en jejeso/TinyStories-Instruct-1M-FI.

## Capacidades

- Generación de texto narrativo corto y de instrucciones sencillas en finés, limitada al alcance del modelo base TinyStories.
- Aprendizaje de instrucciones básicas (formato instruct del dataset sintético), sin garantías de seguimiento fiable fuera de ese dominio.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de razonamiento multi-paso, modo thinking, visión ni audio documentados.
- Multilingüismo restringido: únicamente finés como idioma declarado; no se documenta cobertura de otros idiomas.
- Uso mediante PEFT: se carga el modelo base con `AutoModelForCausalLM` y se le aplica `PeftModel.from_pretrained`.

## Casos de uso

- Investigación sobre entrenamiento sin PyTorch: el repositorio sirve como referencia reproducible para implementar LoRA desde cero con NumPy y validar gradientes y actualizaciones sobre un transformer pequeño.
- Experimentos de ajuste en hardware restringido: el caso documentado (CPU de un teléfono, 103 minutos, 24.500 ejemplos) permite estudiar el coste real de afinar modelos con recursos mínimos.
- Estudio de datos sintéticos multilingües: permite evaluar cuánta calidad en finés se obtiene al afinar solo con 24.500 ejemplos generados sintéticamente frente a datos reales.
- Docencia y divulgación: ejemplo didáctico de PEFT con un modelo lo bastante pequeño para inspeccionar pesos, gradientes y capas en un portátil.
- Prototipado de generación de cuentos breves en finés para pruebas de pipeline (tokenización, decodificación, evaluación de pérdida) antes de pasar a un modelo mayor.
- Evaluación de fusionado de adaptadores: la existencia de la versión fusionada (TinyStories-Instruct-1M-FI) permite comparar el comportamiento del adaptador PEFT frente a los pesos combinados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la evolución de la pérdida de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 11,5522 |
| Perdida de validacion final | 3,7831 |
| Ejemplos de entrenamiento | 24.500 |
| Epocas | 1 |
| Tiempo de entrenamiento | 103,3 minutos (CPU de telefon o) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por la familia del modelo base (GPT-Neo de escala reducida), cabe en CPU y en GPU de gama baja, pero el dato exacto no está documentado.
- GPU recomendadas: no disponible; el autor documenta entrenamiento en CPU de teléfono, lo que sugiere que la inferencia funciona sin GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no se especifica.
- Opciones de despliegue: PEFT + Transformers (flujo documentado en la model card con `PeftModel` y `AutoModelForCausalLM`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-1M-FI-LoRA (este) | no disponible (base GPT-Neo reducida) | no disponible | perdida de validacion 3,7831 | no disponible | Hugging Face, 26 descargas |
| roneneldan/TinyStories-Instruct-1M (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| jejeso/TinyStories-Instruct-1M-FI (fusionado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera de la propia familia TinyStories.

## Limitaciones y advertencias

- Calidad limitada del finés: el autor lo declara explícitamente ("Finnish quality is limited").
- Datos 100 % sintéticos: sesgos y errores del generador sintético se trasladan al modelo; no hay verificación con corpus reales de finés.
- Modelo experimental y pequeño: no apto para producción ni para tareas de razonamiento complejo.
- Ventana de contexto no documentada: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Licencia no disponible: antes de cualquier uso comercial hay que consultar la licencia del modelo base y la del adaptador, que no se indican en la ficha.
- Riesgo de alucinación elevado por el tamaño reducido del modelo base y por la naturaleza sintética de los datos.
- Requiere cargar el modelo base con PEFT; no es un modelo autónomo salvo en la versión fusionada.
- Sin benchmark público: no hay evidencia independiente de rendimiento más allá de la pérdida de validación reportada por el autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Versión fusionada: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI
- Dataset sintético: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
