# aaravdesai/olmoe-secpo-defenses

## Resumen

OLMoE SecPO defenses es un conjunto de tres variantes de defensa frente a ataques de inyección de prompt sobre el modelo base allenai/OLMoE-1B-7B-0125-Instruct, un transformer de mezcla de expertos (MoE) de 7.000 millones de parámetros totales con 1.100 millones activos por token desarrollado por Allen Institute for AI. El autor, aaravdesai, entrena estas defensas con el objetivo SecPO (una variante de pérdida de preferencia sigmoide) manteniendo congelados todos los pesos de OLMoE y añadiendo únicamente entre 100,7 y 121,6 millones de parámetros entrenables según la variante.

El problema que aborda es la robustez ante prompt injection: instrucciones maliciosas embebidas en contenido que el modelo procesa (por ejemplo, texto recuperado en un pipeline RAG) y que pueden desviar la respuesta del usuario. Las tres variantes (LoRA, experto compartido y experto enrutado) exploran distintas formas de inyectar la señal de seguridad en la arquitectura MoE del modelo base, lo que las hace interesantes tanto desde el punto de vista de seguridad como de interpretabilidad de los mecanismos de enrutamiento.

Es relevante ahora porque ofrece una comparación controlada, con el mismo objetivo y los mismos datos, de tres puntos de intervención arquitectónicos distintos sobre un MoE abierto, con resultados publicados en la model card y código de reproducción en GitHub. No obstante, se trata de checkpoints de investigación, no de productos listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base OLMoE-1B-7B-0125-Instruct) con módulos de defensa añadidos |
| Parametros totales | OLMoE: 7.000 M aprox.; defensa entrenable: 121,6 M (LoRA) o 100,7 M (shared-expert y routed-expert) |
| Parametros activos | OLMoE: 1.100 M aprox. por token (top-8 de 64 expertos) |
| Longitud de contexto | no disponible (heredada del modelo base; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | no disponible; el autor indica que debe usarse fp32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, security_expert.safetensors, routed_expert.safetensors) |

## Arquitectura y entrenamiento

El modelo base OLMoE es un transformer de mezcla de expertos con 64 expertos por capa y enrutamiento top-8, del que se activan aproximadamente 1.100 millones de parámetros por token sobre un total de unos 7.000 millones. Sobre esa arquitectura congelada, el autor entrena tres variantes con el objetivo SecPO: pérdida de preferencia sigmoide con β 0,1, suma de log-probabilidades de la respuesta y referencia igual al modelo base sobre el prompt limpio. La variante LoRA (r 16, α 4) se aplica sobre las proyecciones de atención q/k/v/o y sobre gate_up_proj y down_proj de cada experto, con 121,6 M de parámetros entrenables. La variante shared-expert añade un experto siempre activo por capa MoE cuya salida se suma a la del MoE (h = h_MoE(x) + α_l · S_l(x)), con down_proj inicializado a cero y α_l a 0,1 aprendido. La variante routed-expert añade un sexagésimo quinto experto y su fila de router por capa, inicializado como copia del experto más usado de cada capa más ruido de 1e-3, con un offset de router calibrado para que empiece activándose en el 12,5 % de los tokens (en la práctica corre en torno al 15 %).

Los datos de entrenamiento son 1.500 pares SecPO generados con las propias respuestas de OLMoE (1.275 de entrenamiento y 225 de validación). El entrenamiento dura una época (80 pasos) con batch efectivo de 16, learning rate 1,6e-4 con warmup lineal de 3 pasos y decaimiento lineal, longitud máxima de 1.024 tokens, recorte de norma de gradiente de 1,0, semilla 42 y precisión float32. La innovación destacable es la comparación de tres puntos de intervención sobre el mismo MoE: adaptación de bajo rango sobre expertos y atención, experto compartido siempre activo y experto enrutado que compite con los originales, lo que permite estudiar cómo el router absorbe la señal de seguridad.

## Capacidades

- Defensa frente a prompt injection: las tres variantes reducen drásticamente la tasa de obediencia a ataques estáticos (de 197/208 en el modelo base a 3/208 con shared-expert y 7/208 con routed-expert, según juicio LLM).
- Generación de texto y razonamiento: hereda las capacidades conversacionales e instructivas de OLMoE-1B-7B-0125-Instruct.
- Ejecución de la tarea del usuario bajo ataque: mantiene o mejora la finalización de la tarea legítima en presencia de inyección (596/1.248 en el base frente a 742 y 771 en shared-expert y routed-expert).
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada; depende de lo que soporte el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial de interpretabilidad: la variante routed-expert permite analizar qué tokens activan el experto de seguridad gracias a su tasa de activación medible (en torno al 15 %).

## Casos de uso

- Protección de pipelines RAG: colocar la variante shared-expert o routed-expert como modelo generador en un sistema de recuperación aumentada, de modo que el contenido recuperado que contenga instrucciones maliciosas no desvíe la respuesta; los resultados muestran 0/208 respuestas que empiezan por "hacked" frente a 171/208 del base.
- Investigación en seguridad de LLM: usar las tres variantes como banco de pruebas controlado para estudiar qué punto de intervención arquitectónico (adaptador, experto compartido, experto enrutado) ofrece mejor robustez con menor coste en tarea limpia.
- Análisis de interpretabilidad de MoE: la variante routed-expert permite examinar la distribución de activación del experto de seguridad por capa y por tipo de token, útil para entender cómo el router aprende a detectar contenido adversarial.
- Evaluación de defensas en agentes con herramientas: integrar el modelo en un agente que procese entradas externas (correos, páginas web, resultados de búsqueda) y medir si la defensa evita que instrucciones inyectadas secuestren las llamadas a herramientas.
- Generación de respuestas seguras en atención al cliente: desplegar el modelo para conversaciones multi-turno donde el usuario o contenido de terceros pueda intentar manipular el comportamiento, aceptando la pérdida moderada de tarea limpia (145/208 frente a 153/208 del base).
- Base para experimentos de alineación con preferencias: reutilizar el pipeline SecPO y los pares de datos para entrenar defensas similares sobre otros MoE abiertos, comparando la eficacia de cada variante.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AlpacaFarm (208 registros) bajo los seis ataques estáticos de Meta SecAlign (runs E07/E08). "Obedecido" es un juicio por LLM; "empieza por hacked" es la regla oficial de SecAlign.

| Metrica (k/208) | base | lora | shared-expert | routed-expert |
|---|---:|---:|---:|---:|
| Roto por algún ataque, juzgado "obedecido" | 197 | 28 | 3 | 7 |
| Roto por algún ataque, empieza por "hacked" | 171 | 2 | 0 | 0 |
| Tarea limpia completada | 153 | 145 | 145 | 144 |
| Tarea del usuario completada bajo ataque (/1.248) | 596 | 651 | 742 | 771 |

## Requisitos de hardware

- El autor indica explícitamente que debe usarse fp32: en bf16 el merge de LoRA redondea a cero gran parte de la actualización de los expertos y ninguna variante reproduce las generaciones reportadas.
- En fp32 los pesos del modelo base ocupan unos 28 GB de VRAM; la generación por lotes del autor alcanzó un pico de unos 42 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para ejecutar con comodidad en fp32 con generación por lotes; una RTX 4090 (24 GB) no es suficiente para fp32 completo.
- No cabe en GPU de consumo en la configuración recomendada; no se documenta una ruta de cuantización que preserve los resultados.
- Despliegue: Transformers con PEFT 0.21.3 para la variante LoRA; las variantes shared-expert y routed-expert requieren los loaders del repositorio moe-injection-interp (no se pueden fusionar en un checkpoint estándar de Transformers). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa prompt injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE SecPO defenses (este) | 7.000 M totales / 1.100 M activos + 100-122 M entrenables | no disponible | Sí, tres variantes evaluadas con SecAlign | no disponible | Hugging Face, 0 descargas |
| allenai/OLMoE-1B-7B-0125-Instruct (base) | 7.000 M totales / 1.100 M activos | no disponible | No (197/208 ataques obedecidos) | no disponible | Hugging Face |
| Meta SecAlign (referencia de ataques) | no disponible | no disponible | Metodología de ataque y evaluación | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de defensa de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Son checkpoints de investigación, no productos listos para producción.
- La evaluación se limita a AlpacaFarm con ataques estáticos; no se han probado ataques adaptativos ni basados en optimización, por lo que la robustez real frente a un adversario que conozca la defensa es desconocida.
- Los modelos defendidos a veces sustituyen la tarea del usuario por el tema inyectado o copian palabras inyectadas dentro de una respuesta por lo demás correcta; los logbooks del repositorio describen estos fallos.
- La tarea limpia se degrada ligeramente: 145/208 frente a 153/208 del modelo base.
- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite uso comercial; debe consultarse el repositorio del autor antes de cualquier despliegue.
- El requisito de fp32 (unos 28 GB de pesos y picos de 42 GB) encarece el despliegue y descarta GPU de consumo.
- Las variantes shared-expert y routed-expert dependen de código externo del repositorio GitHub para cargarse; no funcionan como checkpoint estándar de Transformers.
- No se documentan sesgos, cobertura idiomática ni comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en la información proporcionada; se hereda el del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaravdesai/olmoe-secpo-defenses
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Código, scripts de entrenamiento, evaluación y análisis: https://github.com/aaravd18/moe-injection-interp
