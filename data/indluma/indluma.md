# indluma/IndLuma

## Resumen

IndLuma es un Industrial Foundation Model (IFM) orientado a industrias de proceso continuo, desarrollado por MDIRI (organización indluma en Hugging Face). Se presenta como un modelo fundacional unificado acompanado de un componente propietario denominado Industrial Harness, que inyecta conocimiento de proceso como reglas y restricciones, ejecuta bucles de verificación-ejecución-comprobación dentro de un alcance autorizado y ofrece soporte a la decisión del operador con un humano en el bucle. Su rasgo diferencial es que incorpora de forma nativa un modelo fundacional de series temporales para pronóstico de proceso, en lugar de anadirlo mediante ajuste fino posterior.

El modelo se posiciona para soporte a la decisión en industrias como cemento, fibra de vidrio, cerámica, papel y aceites comestibles, además de apoyo a operaciones de aviación (planificación de rutas, optimización de carga y gestión de inventario), siempre con revisión humana antes de la ejecución. Es relevante ahora porque propone una arquitectura de "modelo + arnés de reglas" específica para entornos industriales, un nicho poco cubierto por los modelos generalistas.

Es crítico senalar que los pesos NO están publicados y que el acceso por API está restringido a China en el momento de redactar esta ficha: la model card documenta el modelo tal como se despliega, no es una página de descarga. No se dispone de datos sobre arquitectura interna (transformer, MoE, híbrida), número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional unificado + Industrial Harness (arnés de reglas y restricciones); arquitectura interna concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); no se declaran otros idiomas |
| Licencia | other (licencia propietaria no especificada) |
| Formato de pesos | No disponible (los pesos no están publicados) |

## Arquitectura y entrenamiento

IndLuma se describe como un modelo fundacional unificado para datos de proceso industrial que se combina con un Industrial Harness. El Harness incorpora mecanismos y procedimientos operativos como reglas y restricciones, ejecuta bucles de verificación-ejecución-comprobación dentro de un alcance validado y autorizado, y proporciona soporte a la decisión del operador con supervisión humana. Adicionalmente, el modelo base incluye de forma nativa un modelo fundacional de series temporales para pronóstico de proceso, presentado como capacidad de primera clase y no como un complemento ajustado.

No se ha publicado información sobre el tipo de arquitectura interna (transformer, MoE, SSM o híbrida), el número de parámetros, el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Soporte a la decisión del operador en industrias de proceso continuo: recomendaciones de optimización de proceso, revisión de pronósticos y preguntas y respuestas sobre proceso.
- Pronóstico de series temporales de proceso de forma nativa (capacidad integrada en el modelo base).
- Inyección de conocimiento de proceso como reglas y restricciones a través del Industrial Harness.
- Ejecución de bucles de verificación-ejecución-comprobación dentro de un alcance validado y autorizado.
- Soporte a operaciones de aviación: planificación de rutas, optimización de carga y recomendaciones de gestión de inventario.
- Operación con humano en el bucle para todas las recomendaciones antes de su ejecución.
- No se documenta soporte de tool calling, function calling, agentes autónomos, modo de razonamiento explícito (etiquetas think), visión ni audio.

## Casos de uso

- Optimización de mezclas en cemento: el modelo revisa parámetros de proceso y recomienda ajustes de mezcla para reducir coste, con el operador validando la recomendación antes de aplicarla; en el lanzamiento se atribuyó una reducción del 1,3 % en coste de mezcla en una línea concreta.
- Gestión de consumo energético en líneas continuas: análisis de variables de proceso y pronóstico para proponer ajustes que reduzcan consumo de electricidad y carbón, sujeto a revisión humana; se reportaron reducciones del 5 % en electricidad y del 2 % en carbón en casos de lanzamiento.
- Preguntas y respuestas operativas: consulta en lenguaje natural sobre procedimientos y mecanismos de proceso, apoyada en la inyección de conocimiento del Harness y en modelos de proceso documentados.
- Revisión de pronósticos de producción: uso del modelo de series temporales nativo para generar previsiones de variables de proceso y su posterior revisión por el operador.
- Planificación de rutas y optimización de carga en aviación: recomendaciones de rutas y carga revisadas por operadores antes de ejecutarse.
- Gestión de inventario en entornos operativos: recomendaciones de inventario con validación humana previa.
- Evaluación técnica de modelos industriales: uso de los datasets públicos MdiriBench y mdiri-AIMTD (CC BY 4.0) para comparar capacidades en 179 categorías industriales de nivel medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos en la información disponible. La model card referencia el conjunto público MdiriBench (versión v1.0.3: 179 categorías industriales de nivel medio, 1.000 preguntas de opción múltiple y 500 abiertas, cinco dimensiones generales puntuadas de 0 a 4 por un juez LLM denominado Luna bajo protocolo publicado, máximo bruto 2.500), pero no incluye puntuaciones numéricas del modelo en dicho conjunto. Se indican únicamente resultados atribuidos de casos de lanzamiento: reducción del 1,3 % en coste de mezcla de cemento, del 2 % en consumo de carbón y del 5 % en consumo de electricidad en líneas específicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conocen parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el acceso es únicamente mediante API y restringido a China.
- Latencia y throughput estimados: no disponible.

Al no publicarse pesos, no es posible el despliegue local ni el autoalojamiento; el uso depende de acceso por API, actualmente solo en China y previo contacto con contact@mdiri.com.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndLuma | IFM + Harness + series temporales | No disponible | No disponible | other (propietaria) | API solo en China; sin pesos |
| Modelos fundacionales de series temporales generalistas | Series temporales | No disponible en esta ficha | No disponible | Variable | Variable |
| LLM generalistas de propósito industrial | LLM | No disponible en esta ficha | No disponible | Variable | Variable |

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada para establecer una comparativa cuantitativa fiable. La categoría de modelos fundacionales industriales con arnés de reglas y modelo de series temporales integrado no tiene alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- Pesos no publicados: no existe release de pesos abiertos en el hub; el modelo no se puede descargar ni autoalojar.
- Acceso restringido geográficamente: la API solo está disponible en China; no se ofrecen endpoints fuera de China en el momento de publicar la ficha.
- Licencia "other": no se especifican los términos de uso comercial, restricciones ni obligaciones; debe consultarse con el proveedor antes de cualquier uso productivo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; el modelo se presenta con humano en el bucle precisamente por este motivo.
- Limitaciones de idioma: solo se declara inglés; no hay soporte documentado de castellano ni de otros idiomas.
- El conjunto de evaluación no equivale a una planta real: MdiriBench muestrea de un pool público fijo, algunas descripciones de proceso las compilaron modelos y los registros simulados son supuestos de caso etiquetados por pregunta.
- Cobertura desigual entre industrias: los recuentos de preguntas y las cuotas de cobertura difieren entre las 179 categorías.
- Los resultados de caso no son transferibles automáticamente: las reducciones atribuidas provienen de líneas específicas, no de cualquier planta.
- La anonimización de mdiri-AIMTD no garantiza anonimización irreversible ni privacidad diferencial; el eje temporal y los patrones de cambio permanecen en los datos.
- Uso fuera de alcance: no debe emplearse para operación en lazo cerrado no supervisada de líneas completas, recomendaciones de despacho sin revisión humana, enclavamientos de seguridad o lógica de parada de emergencia, ni como instrumento de cumplimiento o certificación.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/indluma/IndLuma
- Organización en Hugging Face: https://huggingface.co/indluma
- Perfil en ModelScope: https://modelscope.cn/profile/xiaomiaoAI
- Sitio web de MDIRI: https://www.mdiri.com/
- Demo (workbench): https://ifm.mdiri.com/workbench
- Página del modelo en MDIRI: https://www.mdiri.com/llm/
- Dataset MdiriBench: https://huggingface.co/datasets/indluma/MdiriBench
- Dataset mdiri-AIMTD: https://huggingface.co/datasets/indluma/mdiri-AIMTD
- Contacto: contact@mdiri.com
