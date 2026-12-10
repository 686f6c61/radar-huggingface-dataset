# Blaize-AI/Dehazeformert_ResideOUT

## Resumen

Dehazeformer-t - RESIDE-OUT es un modelo de vision para el deshazing (eliminacion de niebla o bruma) de una sola imagen, basado en la arquitectura DehazeFormer en su variante tiny. El modelo original fue desarrollado por IDKiro (Song, Yuda y He, Zhuqing) y entrenado sobre el conjunto de datos RESIDE-OUT (Outdoor Training Set) del benchmark RESIDE. Esta version concreta ha sido optimizada por Blaize-AI para su despliegue sobre aceleradores Blaize Xplorer mediante el SDK Picasso, orientado a inferencia eficiente en el borde.

El modelo resuelve la tarea de restaurar imagenes con niebla, estimando la transmision y la luz atmosferica para recuperar la escena subyacente. La relevancia de esta publicacion radica en que es una version empaquetada y optimizada para hardware especifico (Graph Streaming Processor de Blaize), no un checkpoint entrenado desde cero. El repositorio contiene un unico artefacto en formato `.bm` con cuantizacion AMP y resolucion de entrada fija de 256x256.

No se dispone de informacion sobre el numero de parametros, longitud de contexto (no aplica, es un modelo de vision) ni idiomas soportados. El tamano del repositorio es de 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos pueden no estar alojados o que el artefacto es extremadamente pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DehazeFormer, variante tiny) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | INT8, BF16, AMP (mixed precision INT8+BF16) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | `.bm` (formato propietario Blaize para GSP) |

## Arquitectura y entrenamiento

DehazeFormer es un Vision Transformer disenado especificamente para la tarea de single image dehazing. La variante tiny reduce el numero de bloques y dimensiones del transformer respecto a las variantes base y large. El modelo original fue implementado en PyTorch y entrenado sobre RESIDE-OUT, el subconjunto de entrenamiento en exteriores del benchmark RESIDE (RESIDE-beta, OTS). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo).

La innovacion principal de esta publicacion no reside en el entrenamiento, sino en la optimizacion para hardware Blaize GSP mediante el SDK Picasso. El modelo se ha convertido a un grafo nativo para el acelerador, con cuantizacion AMP que combina INT8 y BF16 para equilibrar precision y velocidad. La resolucion de entrada esta fijada en 256x256. No se detallan en la informacion disponible innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Deshazing de imagenes: restauracion de escenas con niebla o bruma a partir de una unica imagen de entrada.
- Inferencia en el borde: optimizado para ejecutarse en aceleradores Blaize Xplorer con bajo consumo y baja latencia.
- Cuantizacion AMP: soporta ejecucion en mixed precision (INT8+BF16) para maximizar throughput.
- Resolucion fija de entrada: 256x256 pixeles.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades mas alla del dehazing.

## Casos de uso

- Vigilancia y seguridad en exteriores: el modelo puede procesar fotogramas de camaras IP en condiciones de niebla para mejorar la visibilidad antes de un pipeline de deteccion de objetos, aprovechando la baja latencia del GSP en el borde.
- Vehiculos autonomos y ADAS: integrado en el procesamiento de camaras a bordo para limpiar imagenes antes de la percepcion, con la ventaja de ejecutarse en hardware de bajo consumo.
- Drones de inspeccion: aplicable a la captura de imagenes aereas en condiciones de bruma, donde el modelo restaura el contraste en tiempo real sobre el acelerador embarcado.
- Fotografia computacional: post-procesado automatico de imagenes en aplicaciones moviles o camaras conectadas, usando la cuantizacion INT8 para minimizar el consumo.
- Monitorizacion medioambiental: mejora de imagenes de satelite o camaras de campo en entornos con niebla para su posterior analisis.
- Sistemas de vision industrial: limpieza de imagenes en entornos con vapor o particulas en suspension antes de tareas de inspeccion de calidad.
- Investigacion en dehazing: punto de partida reproducible (licencia MIT) para comparar variantes tiny de DehazeFormer sobre RESIDE-OUT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador Blaize Xplorer AI (requisito especifico del artefacto `.bm`).
- SDK Picasso de Blaize instalado y configurado para cargar y ejecutar el modelo.
- VRAM estimada: no disponible (el modelo se ejecuta sobre GSP, no sobre GPU convencional).
- GPU recomendadas: no aplica para el artefacto `.bm`; el modelo original en PyTorch podria ejecutarse en GPU, pero no se especifican requisitos.
- Cabe en consumer GPU: no disponible para el artefacto optimizado; no aplica al formato `.bm`.
- Opciones de despliegue: Blaize Picasso SDK (unica via documentada); el modelo original PyTorch podria desplegarse con PyTorch estandar, pero no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehazeformer-t - RESIDE-OUT (este) | no disponible | no aplica | Dehazing | MIT | Hugging Face (artefacto `.bm`) |
| DehazeFormer original (tiny) | no disponible | no aplica | Dehazing | MIT | GitHub IDKiro/DehazeFormer |
| Otras variantes DehazeFormer (base, large) | no disponible | no aplica | Dehazing | MIT | GitHub IDKiro/DehazeFormer |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El artefacto esta atado al hardware Blaize Xplorer y al SDK Picasso; no es ejecutable en GPU o CPU convencionales sin conversion.
- La resolucion de entrada esta fijada en 256x256, lo que limita su uso en imagenes de alta resolucion sin reescalado.
- Solo se incluye la variante AMP; no se ofrecen artefactos INT8 puro ni BF16 puro en el repositorio.
- El tamano del repositorio es de 0.0 GB, lo que puede indicar que los pesos no estan efectivamente alojados o que el artefacto es minimo; conviene verificar la integridad antes de usarlo.
- Riesgo de alucinacion: en modelos de restauracion de imagen, puede generar texturas o detalles inexistentes en zonas con niebla densa.
- Sesgos: no documentados; el entrenamiento sobre RESIDE-OUT puede no generalizar bien a otros tipos de niebla (interiores, nocturna, densa).
- Licencia MIT para el modelo, pero Blaize declara que se trata de contenido de terceros y no ofrece garantias de no infraccion de propiedad intelectual.
- No apto para produccion sin validacion previa en el hardware objetivo y con el SDK correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/Dehazeformert_ResideOUT
- Repositorio original DehazeFormer: https://github.com/IDKiro/DehazeFormer
- Dataset RESIDE: https://github.com/Boyiliee/RESIDE-dataset-link
- Blaize: https://www.blaize.com
