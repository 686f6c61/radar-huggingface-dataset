# junmo-k/valen-4b-ane

## Resumen

Valen-4b-ane es un paquete de pesos convertidos del modelo Valen-Decision-1.5-4B, un modelo de decisión multimodal (texto e imagen) de 4 000 millones de parámetros desarrollado por Valen-Team. La conversión, publicada por el usuario junmo-k, adapta el modelo original para ejecutarse en la Apple Neural Engine (ANE) mediante el runtime ANERun, lo que permite inferencia completamente local en hardware Apple Silicon sin depender de GPU dedicadas ni de servicios en la nube.

El modelo resuelve una tarea concreta: emitir decisiones sobre opciones candidatas a partir de entradas de texto o imagen, devolviendo probabilidades por opción en lugar de texto libre generativo. Esto lo hace adecuado para sistemas de clasificación, enrutamiento o selección de acciones dentro de agentes, donde se necesita una salida estructurada y una latencia predecible.

La relevancia actual del paquete reside en su enfoque de despliegue: cuantización a FP16 con correcciones específicas para las limitaciones numéricas del Neural Engine (los productos por debajo del rango normal FP16 se truncan a cero) y resolución del bloque recurrente mediante complementos de Schur. El bundle ocupa 9,75 GB y solo es compatible con arquitecturas concretas (M4 base `h16g` y M5 Ultra `h17d`), lo que lo convierte en una pieza muy especializada dentro del ecosistema de inferencia local en Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) con bloque recurrente; conversión optimizada para Apple Neural Engine |
| Parametros totales | 4 000 millones (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (conversión con escalado por potencias de dos y resolución de bloque recurrente por complementos de Schur); FP32 en el modelo de referencia |
| Idiomas soportados | Inglés y coreano (según los conjuntos de evaluación descritos en la model card); no se detalla la cobertura completa |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete propietario de ANERun (no safetensors ni GGUF); instalación vía `anerun models install` |

## Arquitectura y entrenamiento

La model card de esta conversión no describe el entrenamiento del modelo original; remite a la model card de Valen-Team/Valen-Decision-1.5-4B para los detalles de entrenamiento y calidad de tarea. Lo que sí se documenta es el proceso de conversión: se partió de la revisión `9b0cacc` del modelo base y se adaptó para el runtime ANERun 0.3.6 o superior. La conversión a FP16 escala los operandos de las matrices por potencias de dos, porque el Neural Engine trunca a cero los productos por debajo del rango normal de FP16, y resuelve el bloque recurrente mediante complementos de Schur. Esta técnica redujo la diferencia máxima respecto al modelo original en FP32 sobre CPU de 0,036 (revisión anterior) a 0,0048 en entradas cortas y 0,0027 en entradas largas.

El instalador verifica 101 activos y 141 funciones nativas, y la instalación en un almacén ANERun vacío tardó 392 segundos con cachés del sistema operativo ya presentes. Las arquitecturas cualificadas son M4 base (`h16g`) y M5 Ultra (`h17d`), probadas en un Mac mini de 16 GB y un Mac Studio con macOS 27, Xcode 27.1 y Metal Toolchain. Otros chips (M4 Pro, M4 Max, M5, M5 Pro, M5 Max y toda la gama M1-M3) no están soportados todavía.

## Capacidades

- Decisiones multimodales: procesa entradas de texto e imagen y devuelve probabilidades sobre opciones candidatas, no generación de texto libre.
- Salida estructurada por opción: cada respuesta incluye la decisión elegida y el uso de tokens, lo que facilita la integración en pipelines deterministas.
- Procesamiento de imagen: una entrada de imagen de 133 tokens se resolvió correctamente en las pruebas de paridad.
- Multilingüe limitado: evaluado en inglés y coreano; no se documenta cobertura adicional.
- Ejecución local en ANE: inferencia sin GPU dedicada ni conexión a red, con memoria del driver ANE de 8,21 GiB tras texto y 8,85 GiB tras imagen (con el modelo cargado e inactivo).
- Descarga en reposo: dos segundos después de la descarga por inactividad, la memoria del driver ANE bajó a 22 MiB.
- No se documentan capacidades de tool calling, agentes multi-paso, modo thinking, audio ni generación de código.

## Casos de uso

- Clasificación y enrutamiento local en macOS: el modelo puede decidir entre opciones predefinidas (categoría de ticket, intención de usuario, acción siguiente) ejecutándose íntegramente en el Neural Engine, sin enviar datos a la nube.
- Asistentes de accesibilidad en Apple Silicon: al procesar imagen y texto con latencia cálida de 821 ms para una imagen de 133 tokens, encaja en interfaces que necesitan respuesta casi interactiva en local.
- Filtrado y moderación de contenido: la salida probabilística por opción permite umbrales ajustables para decidir si un contenido se acepta, se revisa o se bloquea, con paridad verificada frente al modelo FP32.
- Selección de acciones en agentes embebidos: dentro de un bucle de agente, el modelo elige entre candidatos discretos (herramientas, rutas, respuestas) con una latencia cálida de 381-418 ms en entradas de 70-110 tokens.
- Procesamiento por lotes de documentos cortos en local: entradas largas (evaluadas como "long inputs") se resolvieron en 7,1 s en M4 y 3,3 s en Mac Studio, adecuado para pipelines nocturnos o de escritorio.
- Prototipado de modelos de decisión en investigación: la paridad documentada (52 de 52 respuestas coincidentes con el original en FP32 sobre CPU) permite usar esta conversión como referencia reproducible en estudios de cuantización.
- Despliegue en entornos con requisitos de privacidad: al no requerir red ni GPU externa, sirve para aplicaciones sanitarias, legales o financieras en Mac que no pueden enviar datos fuera del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí reporta mediciones de paridad y latencia frente al modelo original:

| Medición | Resultado |
|---|---|
| Paridad de decisiones (44 entradas cortas + 8 largas, inglés y coreano) | 52 de 52 respuestas coincidentes con el original FP32 en CPU, en ambos Mac |
| Diferencia máxima de probabilidad, entradas cortas | 0,0048 (mediana 0,00056) |
| Diferencia máxima de probabilidad, entradas largas | 0,0027 (mediana 0,0015) |
| Diferencia máxima de probabilidad, imagen | 0,000016 |
| Diferencia máxima de probabilidad, revisión anterior | hasta 0,036 |
| Latencia primera petición, texto 70-110 tokens | 733-974 ms |
| Latencia petición cálida, texto 70-110 tokens | 381-418 ms |
| Latencia primera petición, imagen 133 tokens | 1 371 ms |
| Latencia petición cálida, imagen 133 tokens | 821 ms |
| Latencia cálida, entradas cortas (mediana) | 446 ms en M4, 280 ms en Mac Studio |
| Latencia cálida, entradas largas | 7,1 s en M4, 3,3 s en Mac Studio |
| Memoria del driver ANE en reposo (modelo cargado) | 8,21 GiB tras texto, 8,85 GiB tras imagen |
| Memoria del driver ANE tras descarga por inactividad | 22 MiB |

## Requisitos de hardware

- Arquitecturas soportadas: únicamente M4 base (`h16g`) y M5 Ultra (`h17d`). No funcionan M4 Pro, M4 Max, M5, M5 Pro, M5 Max ni la gama M1-M3.
- Memoria: probado en un Mac mini de 16 GB y un Mac Studio; el driver ANE consume 8,21-8,85 GiB con el modelo cargado, por lo que 16 GB de memoria unificada es el mínimo práctico documentado.
- Espacio en disco: la descarga es de 9,75 GB, más espacio adicional para compilación y caché nativa.
- Software: macOS 27, Xcode 27.1, Metal Toolchain y ANERun 0.3.6 o superior.
- Despliegue: exclusivamente mediante el runtime ANERun (`anerun models install --model valen-4b` y `anerun serve --model valen-4b`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias cálidas de 280-446 ms para entradas cortas y 3,3-7,1 s para entradas largas; la primera petición en un servidor recién arrancado tarda aproximadamente el doble. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Valen-Decision-1.5-4B sería la referencia natural, pero no se incluyen sus especificaciones completas (contexto, benchmarks, licencia) más allá de la licencia Apache-2.0 heredada y la revisión `9b0cacc`. Otras conversiones de ANERun mencionadas de pasada en la model card ("other ANERun decision packages") no se identifican por nombre ni se detallan.

## Limitaciones y advertencias

- Compatibilidad de hardware extremadamente restringida: solo M4 base y M5 Ultra; el resto de chips Apple Silicon queda excluido por ahora.
- Dependencia de un runtime propietario (ANERun) y de un formato de pesos no estándar; no es portable a otros motores de inferencia.
- Idiomas documentados limitados a inglés y coreano; se desconoce el comportamiento en castellano u otros idiomas.
- No es un modelo generativo de texto libre: emite decisiones sobre opciones candidatas, lo que limita su uso a tareas de clasificación o selección predefinidas.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de un modelo de decisión, el riesgo se traslada a elecciones incorrectas entre opciones.
- Sesgos conocidos no documentados.
- La paridad se midió sobre un conjunto reducido (52 entradas); no hay garantía de comportamiento equivalente en dominios fuera de esa distribución.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a las condiciones y avisos del modelo original, que deben revisarse antes de producción.
- El proceso de instalación depende de cachés del sistema operativo: en un almacén vacío tardó 392 segundos, y las actualizaciones pueden requerir recompilación de partes cuya caché de dispositivo ya no coincide.
- El uso de memoria del driver ANE (hasta 8,85 GiB) puede ser problemático en Mac de 16 GB con otras cargas concurrentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/valen-4b-ane
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Revisión del modelo base usada en la conversión: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B/tree/9b0cacc976d7fb72f252ee1adb1564f5f15e462c
- Runtime ANERun: https://github.com/junmo-kim/ANERun
