# Muath-S-Alshammari/labor-complaint-triage-arabert-category

## Resumen

El modelo `labor-complaint-triage-arabert-category` es un clasificador de texto en arabe especializado en la categorizacion de reclamaciones laborales. Lo desarrolla Muath-S-Alshammari como parte del proyecto de codigo abierto labor-complaint-triage, y se obtiene mediante fine-tuning del modelo base `aubmindlab/bert-base-arabertv02`, un BERT de 135 millones de parametros preentrenado en arabe. El modelo resuelve un problema concreto de triaje: dado el texto libre de una queja laboral, asigna una de cinco categorias (salarios, entorno laboral, contratos, contratacion y vacaciones).

Se trata de un modelo encoder-only de la familia BERT, con 135.197.189 parametros totales y una ventana de contexto efectiva de 128 tokens, que es la longitud maxima usada durante el entrenamiento. Su relevancia radica en que demuestra un flujo de trabajo completo de clasificacion con revision humana selectiva: incorpora un umbral de confianza calibrado (0,7437) por debajo del cual la prediccion se deriva a revision humana, alcanzando un 95,9% de precision sobre las predicciones aceptadas.

Es importante subrayar que se trata de un prototipo de investigacion entrenado y evaluado exclusivamente con datos sinteticos generados por un LLM, no un sistema oficial de la autoridad laboral saudita (HRSD). El autor lo declara explicitamente como no apto para tomar decisiones sobre reclamaciones o personas reales. Su licencia MIT y su reducido tamano lo hacen facil de desplegar, pero sus metricas no deben extrapolarse a produccion sin una validacion previa con datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), fine-tuning de aubmindlab/bert-base-arabertv02 |
| Parametros totales | 135.197.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (el autor solo reporta pesos en safetensors; inferencia medida en float32 y bf16 autocast) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base con cabeza de clasificacion de secuencias para cinco etiquetas. Se parte del checkpoint `aubmindlab/bert-base-arabertv02` (revision 016fb9d6768f522a59c6e0d2d5d5d43a4e1bff60) y se aplica un fine-tuning supervisado con entropia cruzada y pesos de clase balanceados calculados a partir del split de entrenamiento. No se aplica normalizacion del texto arabe (`normalize_arabic` desactivado); se entrena sobre texto en bruto.

El conjunto de datos consta de 881 reclamaciones sinteticas generadas por un LLM, divididas de forma estratificada por categoria en 748 filas de entrenamiento y 133 de validacion (val_size 0,15, semilla de particion 42). Se entrenaron tres semillas (42, 43 y 44); el modelo publicado corresponde a la semilla 43, seleccionada por macro-F1 de validacion (0,924). La configuracion de entrenamiento fue: hasta 10 epocas con early stopping (paciencia 2), parada efectiva tras 5 epocas con pesos de la epoca 3, learning rate 2e-05, batch size 16 y max_length 128. El texto de entrenamiento mas largo tiene solo 27 tokens, lo que implica que las reclamaciones mas extensas quedan fuera de distribucion.

## Capacidades

- Clasificacion de texto multietiqueta en cinco categorias: salarios (الأجور), entorno laboral (بيئة العمل), contratos (العقود), contratacion (التوظيف) y vacaciones (الإجازات).
- Prediccion con probabilidades softmax por clase, lo que permite umbralizar la confianza y derivar casos ambiguos a revision humana.
- Manejo de texto arabe en estilo coloquial saudita (mejor rendimiento: macro-F1 0,929 sobre 144 filas) y en arabe estandar moderno (macro-F1 0,849 sobre 36 filas).
- Capacidad de clasificacion sobre subconjunto "hard" (casos dificiles) con macro-F1 0,869 sobre 37 filas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador puro.
- Capacidades multilingues limitadas al arabe; no se reporta rendimiento en otros idiomas.

## Casos de uso

- Triaje inicial de reclamaciones laborales: el modelo clasifica el texto libre de una queja en una de las cinco categorias para enrutarla al equipo o formulario adecuado, reduciendo el tiempo de clasificacion manual en un primer filtro.
- Revision humana asistida: gracias al umbral de confianza (0,7437), las predicciones con baja certeza se derivan automaticamente a un revisor, de modo que el sistema acepta el 85% de los casos con un 95,9% de precision y concentra el esfuerzo humano en el 15% restante.
- Priorizacion de colas de atencion: en un portal de servicios laborales, el clasificador permite agrupar reclamaciones por tematica (por ejemplo, salarios impagados frente a conflictos contractuales) para asignar SLA y equipos distintos.
- Analitica y agregacion de quejas: al etiquetar grandes volumenes de texto, se pueden generar informes de tendencias por categoria (que tipo de reclamacion crece, en que region o periodo) sin lectura manual.
- Filtrado previo en pipelines de NLP: como paso anterior a un modelo generativo o a un sistema de extraccion de entidades, el clasificador reduce el espacio de busqueda y aporta contexto de categoria.
- Prototipado e investigacion en NLP arabe: sirve como linea base reproducible (semillas, splits y hash del test fijados) para experimentos de clasificacion de quejas y para estudiar tecnicas de selective prediction con revision humana.
- Demo educativa de fine-tuning de AraBERT: el repositorio asociado documenta el flujo completo (datos sinteticos, entrenamiento multi-semilla, evaluacion con subconjuntos por estilo), util como plantilla para otros dominios.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 200 filas sinteticas (revisadas por un humano, congeladas con hash SHA-256 y comprobadas frente a duplicados cercanos del train). El modelo publicado (semilla 43) obtiene macro-F1 0,909 y accuracy 0,910; la media sobre 3 semillas es macro-F1 0,930 ± 0,027.

| Etiqueta | Precision | Recall | F1 | Filas de test |
|---|---|---|---|---|
| الأجور (salarios) | 0,923 | 0,900 | 0,911 | 40 |
| بيئة العمل (entorno laboral) | 0,950 | 0,950 | 0,950 | 40 |
| العقود (contratos) | 0,969 | 0,775 | 0,861 | 40 |
| التوظيف (contratacion) | 0,812 | 0,975 | 0,886 | 40 |
| الإجازات (vacaciones) | 0,927 | 0,950 | 0,938 | 40 |

Desglose por estilo y dificultad:

| Subconjunto | n | Macro-F1 |
|---|---|---|
| Estilo MSA (arabe estandar) | 36 | 0,849 |
| Estilo coloquial saudita | 144 | 0,929 |
| Subconjunto "hard" | 37 | 0,869 |

Prediccion selectiva (umbral de confianza 0,7437, medido en float32): cobertura del 85,0% (170 de 200 filas aceptadas), precision sobre aceptadas de 0,959 y 30 filas derivadas a revision. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 para los 135 millones de parametros, mas el overhead de activaciones y tokenizador; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, T4 o incluso en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas las integradas de portatiles con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y exportacion a ONNX o TorchScript para servir a baja latencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano y la longitud maxima de 128 tokens, se espera un throughput alto en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labor-complaint-triage-arabert-category | 135,2 M | 128 tokens | Clasificacion de quejas laborales (5 clases) | MIT | Hugging Face |
| aubmindlab/bert-base-arabertv02 (base) | ~135 M | 512 tokens | Modelo base arabe, sin cabeza de clasificacion | Apache 2.0 (segun el modelo base) | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-msa | ~110 M | 512 tokens | Modelo base arabe MSA | Apache 2.0 | Hugging Face |

La comparacion directa de rendimiento con otros clasificadores de quejas laborales no esta disponible, ya que no se han publicado resultados de benchmarks frente a alternativas en la informacion proporcionada. Frente al modelo base, la diferencia clave es la cabeza de clasificacion especifica y el umbral de revision calibrado; frente a CamelBERT, la diferencia es el dominio de preentrenamiento y la tarea concreta.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos sinteticos generados por un LLM; las reclamaciones reales difieren en vocabulario, longitud, ortografia y ruido, por lo que se esperan puntuaciones inferiores en produccion.
- El conjunto de test es pequeno (200 filas) y la desviacion estandar del macro-F1 entre semillas es de 0,027, de modo que diferencias menores no son significativas.
- El texto de entrenamiento mas largo tiene 27 tokens; las reclamaciones mas extensas quedan fuera de distribucion y el truncamiento a 128 tokens puede perder informacion.
- Los subgrupos de estilo con menos de 30 filas de test no se puntuan: code_mixed (n=3) y non_native (n=17), por lo que no hay evidencia de rendimiento en esos casos.
- El umbral de revision (0,7437) es valido solo para estos pesos exactos y se selecciono sobre validacion; el autor advierte que puede ser ligeramente optimista porque la validacion tambien eligio la semilla.
- El test se puntuo mas de una vez durante el desarrollo (se subio max_epochs de 6 a 10 segun validacion), lo que introduce un sesgo de seleccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea con alta confianza; el mecanismo de revision humana mitiga parcialmente este riesgo.
- No es un sistema oficial de la HRSD ni debe usarse para decisiones sobre reclamaciones o personas reales.
- Sesgos conocidos: no se documentan analisis de sesgo por genero, nacionalidad o region; el desbalance de estilos (coloquial frente a MSA) puede favorecer el coloquial saudita.
- Licencia MIT: permite uso comercial, pero la ausencia de validacion con datos reales desaconseja su uso en produccion sin reentrenamiento y evaluacion adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muath-S-Alshammari/labor-complaint-triage-arabert-category
- Repositorio del proyecto: https://github.com/Muath-S-Alshammari/labor-complaint-triage
- Modelo base AraBERT v02: https://huggingface.co/aubmindlab/bert-base-arabertv02
