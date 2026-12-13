# Meghamsh111/KBOT-models

## Resumen

KBOT-models (publicado también como Ckt-Bot Models) es un repositorio de pesos de visión por computador orientado a la detección de componentes y la segmentación de conductores en diagramas de circuitos eléctricos. Lo desarrolla el autor Meghamsh111 en el marco de un proyecto asociado a HKU ECE (Universidad de Hong Kong, Departamento de Ingeniería Eléctrica y Electrónica), y no es un modelo de lenguaje: es un paquete de tres artefactos de inferencia (un detector YOLO, el modelo base SAM2.1 y un modelo de segmentación ajustado).

El repositorio no entrena un modelo propio desde cero. Reúne un detector YOLO ajustado (`yolo26n-final50.pt`), los pesos preentrenados de SAM2.1 Hiera Large de Meta (`sam2.1_hiera_large.pt`) y un modelo de segmentación de conductores reutilizado de CircuitVision (`circuitvision_finetuned.pth`). El conjunto ocupa 1,82 GB y está pensado para ejecutarse en local dentro de una aplicación mayor (Ckt-Bot) que combina la detección y segmentación locales con un modelo de lenguaje en la nube y verificación mediante SymPy y ngspice.

Su relevancia es limitada y muy específica: cubre el nicho de la lectura automática de esquemáticos de circuitos, un problema de visión con clases y dominios muy concretos. No es un modelo de propósito general, no tiene benchmarks publicados de precisión y su licencia restringe explícitamente la redistribución y el uso comercial sin autorización escrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (detección de objetos) + SAM2.1 Hiera Large (segmentación promptable) + modelo de segmentación de conductores basado en CircuitVision |
| Parametros totales | no disponible (no se publican recuentos; se infiere que SAM2.1 Hiera Large es el componente mayor) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en precisión completa en formato `.pt`/`.pth` |
| Idiomas soportados | en, yue, zh (etiquetas declaradas; relevante solo para la documentación y la interfaz, no para la tarea visual) |
| Licencia | other / mixed-project-and-upstream-terms (material confidencial, sin licencia pública; componentes de terceros sujetos a sus términos originales) |
| Formato de pesos | PyTorch (`.pt`, `.pth`); no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

El repositorio es una colección de tres artefactos con arquitecturas distintas. El detector de componentes es un YOLO (familia Ultralytics, variante `n` de la serie 26 según el nombre de archivo) ajustado para localizar componentes de circuito; su entrenamiento concreto, número de épocas y dataset no se detallan en la model card. El segundo artefacto son los pesos preentrenados de SAM2.1 Hiera Large de Meta, un modelo de segmentación promptable con backbone jerárquico, que se usa como base y no se ha reentrenado. El tercero es `circuitvision_finetuned.pth`, un modelo de segmentación de conductores que, según la propia model card, reutiliza pesos de CircuitVision y no ha sido reentrenado por el proyecto.

No hay información sobre número de tokens, composición de dataset, RLHF/DPO ni innovaciones de decodificación, porque no es un modelo generativo de texto. La única innovación de sistema descrita es de orquestación: la aplicación ejecuta YOLO y SAM en local, construye relaciones de conectividad, delega la lectura del esquemático a un modelo en la nube, calcula con SymPy y verifica con ngspice. Los pesos publicados no incluyen el modelo de lenguaje en la nube, los datos de entrenamiento, los ejemplos de circuitos ni las credenciales de acceso.

## Capacidades

- Detección de componentes de circuito en imágenes de esquemáticos (cajas delimitadoras por componente).
- Segmentación de conductores y de regiones de interés mediante SAM2.1 promptable.
- Segmentación específica de conductores de circuito con el modelo ajustado de CircuitVision.
- Ejecución local de los tres modelos, sin dependencia de servicios externos para la parte visual.
- Integración en un pipeline mayor de lectura de esquemáticos con cálculo simbólico (SymPy) y verificación de simulación (ngspice).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: esas funciones recaen en el modelo de lenguaje en la nube que no forma parte de este repositorio.
- Capacidades multilingües no aplicables a la tarea visual; las etiquetas de idioma (en, yue, zh) corresponden a la documentación.

## Casos de uso

- Digitalización de esquemáticos en papel o PDF: el detector YOLO localiza componentes y SAM2.1 segmenta sus contornos para reconstruir una representación estructurada del circuito, adecuado por su ejecución local y bajo coste frente a soluciones en la nube.
- Extracción de conectividad de conductores: el modelo de segmentación de conductores permite trazar las uniones entre componentes, paso previo a la generación de una netlist.
- Asistencia educativa en electrónica: integrado en Ckt-Bot, permite al estudiante subir un esquemático y obtener una lectura automática con cálculos verificados por SymPy y ngspice.
- Preprocesado para simulación SPICE: la segmentación y detección alimentan la construcción de una netlist que luego se valida con ngspice, reduciendo el trabajo manual de transcripción.
- Control de calidad de documentación técnica: detectar componentes y conductores en diagramas para comprobar que las figuras de un manual son coherentes con el diseño descrito.
- Revisión interna de circuitos en un entorno de investigación: al ser material confidencial de HKU ECE, su uso previsto es la revisión y el estudio internos autorizados, no el despliegue público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que la verificación realizada consistió en ejecutar una instalación limpia sobre un circuito conocido y comprobar la respuesta de forma independiente, y aclara que se trata de una comprobación de entrega y no de un benchmark de precisión del detector ni de circuitos no vistos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para referencia orientativa, SAM2.1 Hiera Large requiere del orden de varios GB de VRAM en FP32; el detector YOLO variante `n` es muy ligero. No se han publicado cifras del proyecto.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de SAM2.1 Large, se recomienda una GPU con al menos 8-16 GB de VRAM para ejecución cómoda; una RTX 4090 o A100 son holgadas para este conjunto.
- GPU de consumo: es plausible que quepa en GPUs de consumo modernas con suficiente VRAM, dado el tamaño moderado del conjunto (1,82 GB de pesos), pero no hay confirmación oficial.
- Opciones de despliegue: PyTorch (librería declarada), con Ultralytics para el detector y el código de SAM2 para el segmentador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KBOT-models (este) | Detección + segmentación de circuitos | no disponible | no aplica | Confidencial, sin licencia pública | Pesos en HF, uso interno autorizado |
| SAM2.1 Hiera Large (Meta) | Segmentación promptable general | no disponible | no aplica | Apache 2.0 (según términos de Meta) | Público en HF |
| YOLO (Ultralytics, variante n) | Detección de objetos general | no disponible | no aplica | AGPL-3.0 / Enterprise | Público |
| CircuitVision | Segmentación de conductores de circuito | no disponible | no aplica | Según repositorio original | Público en GitHub |

La comparación es cualitativa: KBOT-models no aporta un modelo nuevo entrenado desde cero, sino un empaquetado de componentes existentes con ajuste parcial. Frente a SAM2.1 o YOLO en crudo, su valor está en el ajuste al dominio de esquemáticos y en la integración con el pipeline Ckt-Bot; frente a CircuitVision, reutiliza sus pesos sin reentrenar.

## Limitaciones y advertencias

- Licencia restrictiva: el material se declara confidencial y propiedad de HKU ECE; no se concede licencia pública para usar, copiar, modificar, divulgar, distribuir, publicar, sublicenciar ni comercializar sin autorización escrita previa. El aviso advierte de posibles acciones legales.
- Componentes de terceros con términos propios: los pesos de SAM2.1 (Meta) y el detector basado en Ultralytics conservan sus licencias originales, que pueden imponer condiciones distintas (por ejemplo, AGPL en Ultralytics).
- Derechos de redistribución no verificados: la propia model card reconoce que el derecho de redistribución independiente de los pesos SAM ajustados no está confirmado.
- Sin benchmarks de precisión: no hay métricas publicadas de detección o segmentación, ni evaluación sobre circuitos no vistos; el riesgo de falsos positivos o negativos en esquemáticos reales es desconocido.
- Dependencia de un pipeline externo: los pesos no constituyen una aplicación completa; requieren el repositorio Ckt-Bot, un modelo de lenguaje en la nube con cuenta propia y credenciales, y no incluyen datos de entrenamiento ni ejemplos.
- Especificidad de dominio: el ajuste está orientado a diagramas de circuitos; el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no aplica directamente al ser modelos visuales, pero la lectura del esquemático y los cálculos dependen del modelo de lenguaje en la nube, que puede introducir errores; la verificación con SymPy y ngspice mitiga parcialmente este riesgo.
- Idiomas: las etiquetas en, yue y zh no implican soporte multilingüe de la tarea, que es puramente visual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Meghamsh111/KBOT-models
- Repositorio Ckt-Bot en GitHub: https://github.com/meghamshb/Ckt-Bot
- Guía de ejecución: https://github.com/meghamshb/Ckt-Bot/blob/main/run.md
- CircuitVision (pesos reutilizados): https://github.com/JKc66/CircuitVision
- Manifiesto de artefactos: https://huggingface.co/Meghamsh111/Ckt-Bot-models/blob/main/ARTIFACTS.json
- Licencia completa: https://huggingface.co/Meghamsh111/Ckt-Bot-models/blob/main/LICENSE.md
- Avisos de terceros: https://huggingface.co/Meghamsh111/Ckt-Bot-models/tree/main/notices
- Política de propiedad intelectual de HKU: https://www.rss.hku.hk/contracts/ipr
