# nanbxd/FaceFusion-Face-Swap-Hyperswap

## Resumen

FaceFusion Face Swap HYPERSWAP (CPU) es una aplicacion Gradio empaquetada como Space de Hugging Face que implementa un pipeline de intercambio de caras (face swapping) sobre imagenes, ejecutandose integramente en CPU. No se trata de un modelo de lenguaje ni de un modelo fundacional entrenado por el autor, sino de una interfaz que orquesta modelos ONNX preentrenados de la familia Hyperswap (1a y 1b, ambos a 256 px) y el modelo clasico Inswapper-128, junto con mejoradores faciales como GPEN-BFR-512. El autor del repositorio es el usuario nanbxd y se distribuye bajo licencia MIT.

La relevancia de esta publicacion radica en su enfoque de despliegue: al ejecutarse en CPU, elimina la dependencia de GPU y las cuotas asociadas, lo que permite uso ilimitado en el hardware basico de los Spaces gratuitos de Hugging Face. Ademas, incorpora un comprobador de calidad facial previo al intercambio que analiza desenfoque, iluminacion, tamano y angulo de la cara y oclusiones, con el objetivo de evitar resultados deficientes antes de procesar.

Es importante subrayar que la model card no proporciona informacion sobre arquitectura interna de las redes, numero de parametros, datos de entrenamiento ni resultados de benchmarks. La ficha se limita, por tanto, a describir lo que la documentacion del autor expone explicitamente, marcando como "no disponible" todo aquello que no se detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes ONNX de face swapping (Hyperswap 1a/1b a 256 px, Inswapper-128); no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato ONNX) |
| Idiomas soportados | no disponible (procesamiento de imagen, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La publicacion no es un modelo entrenado de novo, sino una aplicacion construida sobre FaceFusion v3.3.2 (edicion modificada) que integra varios modelos ONNX de intercambio facial. Los modelos principales son Hyperswap_1b_256.onnx (descrito por el autor como el de mejor calidad en la mayoria de casos) y Hyperswap_1a_256.onnx (descrito como el mas estable y con menos artefactos), ambos operando a una resolucion de 256 px. Como alternativa clasica se incluye Inswapper-128, que segun la documentacion funciona mejor combinado con el mejorador GPEN-BFR-512.

El pipeline se ejecuta integramente en CPU con Python 3.12 y Gradio 5.50.0. La aplicacion incorpora un selector de cara por orden e indice para escoger que rostro intercambiar cuando se detectan varias caras en la imagen objetivo, y produce salidas en PNG sin perdida de calidad, preservando las dimensiones de la imagen original. No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si los modelos subyacentes emplearon RLHF, DPO o tecnicas equivalentes, ya que dicha informacion no forma parte de la model card.

## Capacidades

- Intercambio de caras entre una imagen fuente y una imagen objetivo, con soporte de multiples modelos (Hyperswap 1b, Hyperswap 1a e Inswapper-128).
- Comprobacion de calidad facial previa al intercambio: deteccion de desenfoque, evaluacion de iluminacion, validacion del tamano de la cara, deteccion de angulos extremos y deteccion de oclusiones.
- Seleccion de cara mediante orden e indice cuando hay multiples rostros en la imagen.
- Mejora facial opcional con GPEN-BFR-512 y otros mejoradores disponibles.
- Salida en PNG de alta calidad sin artefactos de compresion y con preservacion de dimensiones.
- Procesamiento en CPU sin necesidad de GPU ni cuotas de computo.
- Interfaz web Gradio con opcion de duplicar el Space para uso privado e ilimitado.

## Casos de uso

- Prototipado rapido de efectos visuales: un desarrollador puede probar distintos modelos de intercambio facial (1b frente a 1a) sobre un mismo par de imagenes para comparar calidad y artefactos antes de integrar una solucion en produccion.
- Prevalidacion de imagenes en pipelines de edicion: el comprobador de calidad permite descartar automaticamente fotos con desenfoque, iluminacion deficiente u oclusiones antes de enviarlas a un proceso de intercambio, reduciendo el coste de reprocesado.
- Demostraciones educativas de vision por computador: al ejecutarse en CPU y ofrecer una interfaz Gradio, resulta adecuado para talleres o clases donde no se dispone de GPU.
- Generacion de contenido para medios creativos controlados: estudio de avatares o pruebas de vestuario y caracterizacion sobre imagenes de referencia, siempre con consentimiento de las personas implicadas.
- Evaluacion comparativa de mejoradores faciales: combinar Inswapper-128 con GPEN-BFR-512 al 70-80 % de intensidad frente a Hyperswap sin mejorador para determinar que configuracion ofrece mejores resultados en un conjunto de imagenes concreto.
- Despliegue privado en Hugging Face Spaces: duplicar el Space en una cuenta propia para disponer de un entorno de pruebas sin cola de espera y con control total del reinicio del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (como FID, SSIM, identidad o latencia medida) para ninguno de los modelos de intercambio ni para el comprobador de calidad.

## Requisitos de hardware

- VRAM estimada: no aplica; el pipeline esta disenado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica segun la documentacion; el autor indica explicitamente procesamiento basado en CPU.
- Compatibilidad con GPU de consumo: no relevante para esta implementacion, aunque los modelos ONNX podrian ejecutarse en GPU con los runtimes adecuados, extremo no documentado por el autor.
- Opciones de despliegue: Hugging Face Spaces con SDK Gradio 5.50.0 y Python 3.12; tambien es posible duplicar el Space para uso privado.
- Latencia y throughput: no se proporcionan cifras. La documentacion advierte de que si el procesamiento supera los 30 segundos el Space puede congelarse por un fallo conocido de Gradio, lo que sugiere tiempos de procesado del orden de decenas de segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceFusion Face Swap HYPERSWAP (CPU) | no disponible | no aplica | no disponible | MIT | Hugging Face Space |
| Inswapper-128 (integrado en esta app) | no disponible | no aplica | no disponible | incluido en la app | via FaceFusion |
| Hyperswap_1a_256 (integrado en esta app) | no disponible | no aplica | no disponible | incluido en la app | via FaceFusion |
| Hyperswap_1b_256 (integrado en esta app) | no disponible | no aplica | no disponible | incluido en la app | via FaceFusion |

No se dispone de datos publicos en la informacion proporcionada para comparar con alternativas externas como Roop, SimSwap o InsightFace Swap. La comparativa se limita a los modelos que la propia aplicacion integra.

## Limitaciones y advertencias

- Uso etico y legal: el intercambio facial sin consentimiento puede vulnerar derechos de imagen y normativas de proteccion de datos; la licencia MIT del codigo no exime de estas obligaciones.
- Riesgo de suplantacion y desinformacion: la tecnologia permite generar imagenes falsas realistas, por lo que debe emplearse con salvaguardas y transparencia.
- Calidad dependiente de la imagen de entrada: la documentacion recomienda caras frontales, bien iluminadas, nitidas y de mas de 200 px; angulos extremos u oclusiones degradan el resultado.
- Fallos conocidos del modelo 1b: el autor advierte de que Hyperswap_1b puede fallar ocasionalmente en caras concretas, en cuyo caso recomienda usar 1a.
- Inestabilidad del Space: existe un fallo conocido de Gradio que congela el Space si el procesamiento supera los 30 segundos; la solucion indicada es reiniciarlo, lo que requiere haber duplicado el Space.
- Ausencia de datos tecnicos: no se documentan arquitectura interna, parametros, datos de entrenamiento ni benchmarks, lo que dificulta una evaluacion rigurosa del rendimiento.
- Solo procesa la primera cara detectada en el comprobador de calidad: si hay varias caras, el analisis se limita a la primera.
- Restricciones de licencia: la licencia MIT cubre el codigo de la aplicacion, pero no se detalla la licencia de los modelos ONNX subyacentes, por lo que conviene verificar su procedencia antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanbxd/FaceFusion-Face-Swap-Hyperswap
- Documentacion de FaceFusion: https://docs.facefusion.io
- Guia del comprobador de calidad facial (referenciada en la model card): FACE_QUALITY_CHECKER.md
- Resumen de implementacion (referenciado en la model card): IMPLEMENTATION_SUMMARY.md
