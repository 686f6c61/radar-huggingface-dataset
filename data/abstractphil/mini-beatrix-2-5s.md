# AbstractPhil/mini-beatrix-2.5s

## Resumen

mini-beatrix-2.5s es un modelo de lenguaje de 237,9 millones de parámetros desarrollado por AbstractPhil, empaquetado como una distribución del núcleo mini-beatrix-2s junto con una biblioteca de "brazos" (arms) desmontables. El núcleo es un modelo byte-level de atención lineal y splat-attention entrenado sobre 16.101 billones de tokens, finalizado el 31 de agosto de 2026. La versión 2.5s no reentrena el núcleo: sus pesos son bit-idénticos a los de mini-beatrix-2s, y lo que añade es un conjunto de cabezas de parcheo direccionadas por aleph, entrenadas sobre ese núcleo congelado, más el runtime que las monta y desmonta.

El modelo lee bytes UTF-8 en crudo: los `input_ids` son valores de byte entre 0 y 255, sin tokenizador que descargar. Esta decisión de diseño elimina la dependencia de un vocabulario y permite al modelo operar directamente sobre texto sin preprocesado, a costa de secuencias más largas en bytes que en tokens. La arquitectura combina atención lineal con splat-attention, una variante propietaria del autor que no está documentada en detalle en la información disponible.

La relevancia del paquete reside en su mecanismo de brazos: pequeñas cabezas especializadas que se montan sobre el núcleo congelado para tareas concretas (lectura de reglas if-then, escritura de cadenas de razonamiento paso a paso, terminación limpia de turno) y que se desmontan restaurando el núcleo de forma bit-exacta. Esto convierte al modelo en una plataforma de investigación sobre adaptadores ligeros y composición de habilidades, más que en un modelo de propósito general listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer byte-level con atención lineal y splat-attention |
| Parámetros totales | 237.908.285 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors con custom_code |

## Arquitectura y entrenamiento

El núcleo mini-beatrix-2s es un transformer byte-level que sustituye la atención estándar por una combinación de atención lineal y splat-attention. La información disponible no detalla la formulación matemática de splat-attention ni la configuración de capas, cabezas o dimensión oculta. El entrenamiento del núcleo consumió 16.101 billones de tokens y concluyó el 31 de agosto de 2026; no se especifica la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal del paquete 2.5s es el sistema de brazos: cabezas de parcheo pequeñas, direccionadas mediante un mecanismo denominado aleph, entrenadas sobre el núcleo completamente congelado. Cada brazo se entrena con una receta identificada (celdas L1, DIAL, E-I, C1, ECO/L4, E-D0) y se evalúa con un arnés propio del campaign de entrenamiento. El paquete incluye 13 filas sobre 11 ficheros de pesos, seleccionadas de una biblioteca de aproximadamente 80 brazos entrenados. La garantía de "detach is exact" implica que montar y desmontar un brazo produce logits bit-idénticos a los del núcleo desnudo, verificable en cada carga.

## Capacidades

- Generación de texto byte-level sobre UTF-8 crudo, sin tokenizador.
- Lectura y aplicación de reglas if-then sobre palabras inventadas, con respuesta limitada a la palabra final (brazos `rules`, `rules-seed1`, `rules-minted`, `rules-minted-seed1`).
- Escritura de cadenas de razonamiento paso a paso, emitiendo cada inferencia intermedia (brazos `chain`, `chain-plain`, `eco-chain`).
- Terminación limpia de turno con línea en blanco en lugar de continuación indefinida (brazos `stop`, `stop-seed1`, `eco-stop`).
- Composición de dos brazos siempre activos sin mezclador intermedio (brazos `pair`, `eco-pair`).
- Despacho firmado denso con ganancia acotada por uso reciente de cada miembro (brazo `routed-gain`, estado candidato).
- Montaje y desmontaje de brazos en tiempo de ejecución con restauración bit-exacta del núcleo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre adaptadores ligeros: el paquete permite montar y desmontar cabezas entrenadas sobre un núcleo congelado y verificar que la restauración es bit-exacta, lo que sirve para estudiar composición de habilidades sin reentrenar el modelo base.
- Experimentación con razonamiento paso a paso: el brazo `chain` produce cadenas explícitas de inferencia sobre reglas if-then, útil para analizar cómo un modelo pequeño descompone deducciones transitivas en pasos verificables.
- Estudio de terminación de turno: los brazos `stop` y `eco-stop` permiten investigar el control de cuándo un modelo debe dejar de generar, con tasas de parada limpia medidas entre 0,83 y 1,00 según semilla.
- Evaluación de composición de adaptadores: los brazos `pair` y `eco-pair` aplican dos cabezas simultáneamente sin mezclador, lo que permite estudiar interferencia y sinergia entre habilidades en un modelo de 237M.
- Procesamiento de texto sin tokenizador: al leer bytes UTF-8 directamente, el modelo puede aplicarse a flujos donde un vocabulario fijo resulta problemático, como texto con caracteres poco frecuentes o dominios con ortografía irregular.
- Docencia y divulgación sobre arquitecturas byte-level: el tamaño reducido (0,9 GB de repo) y la ausencia de tokenizador facilitan explicar el funcionamiento interno de un modelo de lenguaje en entornos educativos.
- Investigación sobre despacho de expertos ligeros: el brazo `routed-gain` implementa un despacho firmado con ganancia por uso, útil para estudiar mecanismos de enrutamiento en modelos pequeños.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del arnés propio del campaign de entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la nomenclatura del autor.

| Brazo | Métrica | Resultado |
|---|---|---|
| `rules` | palabras no vistas / las ocho originales | 0,640 / 0,960 |
| `rules-seed1` | palabras no vistas / las ocho originales | 0,673 / 0,907 |
| `rules-minted` | palabras acuñadas / ocho originales / no vistas | 0,707 / 0,947 / 0,560 |
| `rules-minted-seed1` | palabras acuñadas / no vistas / coste en texto general | 0,647 / 0,593 / 0,0066 bpb |
| `chain` | cadena / coste en texto general | 0,867 / 0,003 bpb |
| `chain-plain` | cadena | 0,887 |
| `eco-chain` | solo / en pareja / coste silencioso | 0,833 / 0,853 / 0,0054 bpb |
| `stop` | parada limpia | 0,83 (segunda semilla 1,00) |
| `stop-seed1` | parada limpia | 1,00 |
| `eco-stop` | fin de turno en pareja / chat | 0,953 / 1,00 |
| `routed-gain` | cadena | 0,813 (semilla 1: 0,787) |
| `pair` | cadena / fin de turno / tasa de parada | 0,860 / 0,973 / 1,00 |
| `eco-pair` | cadena / fin de turno | 0,853 / 0,953 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 237,9M de parámetros en fp32, aproximadamente 0,95 GB de pesos; en fp16, unos 0,48 GB; en int8, unos 0,24 GB. Añadir overhead de activaciones y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para fp16; una RTX 3060, RTX 4060 o superior cubre el modelo con margen.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: el modelo requiere `trust_remote_code=True` y código propio (`custom_code`), por lo que la integración con vLLM, TGI o llama.cpp no está garantizada ni documentada. El uso previsto es mediante `transformers` con el runtime del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| mini-beatrix-2.5s | 237,9M | no disponible | cc-by-nc-sa-4.0 | Byte-level, atención lineal, brazos desmontables |
| mini-beatrix-2s | 237,9M | no disponible | no disponible | Núcleo base sin brazos |
| Alternativas byte-level de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (byte-level con atención lineal y sistema de adaptadores desmontables) en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, lo que restringe su adopción en productos.
- Solo inglés: la model card declara únicamente el idioma `en`; el comportamiento en otros idiomas no está evaluado.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que impide planificar despliegues con entradas largas.
- Modelo de investigación: los brazos tienen estados "settled (2 seeds)" o "candidate", y el paquete excluye filas refutadas y de control de una biblioteca mayor; no es un producto validado para producción.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de robustez frente a entradas fuera de distribución; el brazo `chain-plain` escribe en texto fuera de dominio.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y complica la auditoría de seguridad.
- Sin datos de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K, por lo que la comparación con otros modelos es imposible con métricas convencionales.
- Sesgos: no se documenta ninguna evaluación de sesgos; al entrenarse sobre datos no especificados, los sesgos son desconocidos.
- El modelo lee bytes, no tokens: las secuencias son más largas y el coste computacional por carácter es mayor que en modelos con tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/mini-beatrix-2.5s
- Modelo base: https://huggingface.co/AbstractPhil/mini-beatrix-2s
- Repositorio de entrenamiento (biblioteca completa de brazos): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
