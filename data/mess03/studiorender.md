# mess03/StudioRender

## Resumen

StudioRender no es un modelo de inteligencia artificial, sino un proyecto de renderizado 3D para Unity. El repositorio de Hugging Face, publicado por el usuario mess03, contiene un proyecto de Unity 2022.3.62f1c1 con pipeline URP 14.0.12 en modo Linear para Windows D3D11, orientado a la reproducción y edición de escenas de estilo anime (con referencias explicitas a un pipeline de renderizado tipo Genshin Impact). El paquete, de aproximadamente 1.0 GB, incluye escenas de ejemplo, shaders personalizados, materiales, herramientas de comparacion visual y scripts de validacion.

El proyecto implementa un pipeline de renderizado personalizado sobre URP Forward con un GBuffer propio de seis objetivos (RT0 a RT5) que almacena normales, albedo, AO, pesos de vegetacion, mascara especular, categoria de material, suavidad y profundidad. Incluye shaders especificos para vegetacion (hierba, flores, copas de arboles), rocas y terrenos con mezcla de capas, asi como modulos de iluminacion diferida, oclusion ambiental (SSAO/HBAO), niebla de altura y postprocesado HDR.

Es relevante para desarrolladores graficos interesados en tecnicas de renderizado estilizado, ya que documenta con detalle la implementacion de shaders, la comparacion contra materiales de referencia y los procedimientos de validacion y reversibilidad del proyecto. No obstante, no es un modelo de lenguaje ni un sistema de IA: no tiene parametros, contexto, licencia declarada ni capacidades de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (proyecto de renderizado 3D para Unity, no es un modelo de IA) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (documentacion en chino e ingles) |
| Licencia | No disponible |
| Formato de pesos | No aplica (proyecto Unity: Assets, Packages, ProjectSettings; shaders HLSL, materiales, escenas .unity) |

## Arquitectura y entrenamiento

No aplica en el sentido de un modelo de IA: no hay arquitectura neuronal, datos de entrenamiento ni proceso de ajuste. Tecnicamente, el proyecto se organiza como un proyecto de Unity con un pipeline de renderizado personalizado denominado StudioURP, construido sobre URP Forward Renderer (no sobre el Deferred nativo de URP). El componente StudioRendererFeature sube el entorno de camara antes de las sombras; URP dibuja los objetos opacos nativos y Studio comparte profundidad con su propio GBuffer para aplicar iluminacion de doble clasificacion antes de finalizar la fase opaca. URP se encarga del cielo y de los objetos transparentes.

El GBuffer consta de seis render targets: RT0 (normal), RT1 (albedo y AO/pesos de vegetacion), RT2 (color especular o segunda normal), RT3 (categoria de material), RT4 (suavidad) y RT5 (profundidad de dispositivo). El consumo estimado es de unos 18 bytes por pixel mas un objetivo R8 de AO a media resolucion, lo que supone aproximadamente 36,1 MiB a 1080p solo para estos objetivos temporales. El proyecto incluye shaders de iluminacion (StudioLight.hlsl), geometria (StudioGeometry.hlsl), oclusion (StudioHorizon.hlsl, StudioResolve.shader) y niebla de altura, con referencias documentadas a shaders descompilados de un pipeline de referencia. No se ha realizado entrenamiento alguno.

## Capacidades

- Renderizado estilizado de escenas 3D en Unity con pipeline URP Forward y GBuffer personalizado de seis objetivos.
- Shaders especializados para superficies (Studio/Surface), vegetacion (Studio/Vegetation), copas de arboles (Studio/Canopy) y terrenos con mezcla de hasta siete capas (Studio/Ground).
- Iluminacion diferida con hasta ocho luces puntuales/focales visibles mas la luz direccional principal, con sombras en tiempo real solo para la luz principal.
- Oclusion ambiental con SSAO a media resolucion (ocho puntos) y variante HBAO de 18 puntos con filtrado bidireccional de profundidad para zonas de arboleda.
- Niebla de altura de una y dos capas, cajas de niebla baja y filtrado con conciencia de profundidad.
- Vistas de diagnostico (albedo, normales, especular, categoria, suavidad, sombras, AO, profundidad).
- Herramientas de comparacion visual: comparador deslizante, comparacion de arboles, comparacion de escena completa y comparacion por etapas del pipeline HDR.
- Sistema de instancias (StudioInstance) para variar color, normal del terreno, peso y fase de viento sin instanciar materiales.
- Scripts de validacion (Verify.ps1) y de restauracion/reversion (RestoreBeforeSlider.ps1, RestoreBeforeTrees.ps1, Rollback.ps1).
- No dispone de capacidades de generacion de texto, codigo, vision por computador, tool calling ni agentes.

## Casos de uso

- Prototipado de renderizado estilizado en Unity: el proyecto sirve como base para estudiar e implementar tecnicas de shading tipo anime (iluminacion de doble clasificacion, vegetacion con doble normal y doble color, rocas con decodificacion RG de normales) en un pipeline URP Forward.
- Comparacion de shaders personalizados frente a materiales de referencia: las herramientas de comparacion deslizante y los scripts de validacion permiten medir el error (MAE8 sobre 0-255) entre el material nuevo y las plantillas originales, util para iterar en la fidelidad visual.
- Desarrollo de vegetacion interactiva: los shaders Studio/Vegetation y Studio/Canopy permiten animar viento, variar color por instancia y gestionar niveles de detalle en hierba, flores y copas de arboles sin duplicar materiales.
- Renderizado de terrenos con mezcla de capas: Studio/Ground usa una textura de pesos en UV0 para mezclar hasta siete capas de altura con normales y suavidad independientes, adecuado para paisajes de gran extension.
- Integracion en flujos de trabajo de arte tecnico: los scripts de reversion y restauracion permiten experimentar con cambios en el pipeline y volver a estados previos de forma controlada, reduciendo el riesgo en produccion.
- Formacion y documentacion tecnica: el repositorio incluye notas detalladas sobre algoritmos, medidas de rendimiento y limitaciones, util como material de referencia para equipos que quieran replicar el pipeline en otros motores o versiones de Unity.
- Validacion automatizada en CI: Verify.ps1 ejecuta pruebas en modo batch de Unity, genera capturas y registros, lo que permite integrar comprobaciones de regresion visual en un pipeline de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto incluye mediciones internas de memoria (aproximadamente 36,1 MiB para los objetivos temporales a 1080p, unos 18 bytes por pixel) y datos de validacion (archivos Validation.txt, TreeValidation.txt, WorldValidation.txt, SliderValidation.txt), pero no cifras de rendimiento comparativas con otros motores o pipelines.

## Requisitos de hardware

- VRAM estimada: no disponible de forma global; el proyecto indica unos 36,1 MiB para los seis render targets temporales a 1080p, sin contar URP, mapas de sombras ni memoria del driver.
- GPU: se ha probado en una GTX 1060, donde RT0 cambia automaticamente a RGBA8 manteniendo los seis objetivos. No se especifican otras GPU recomendadas.
- Compatibilidad consumer: si, segun la prueba en GTX 1060; no hay datos de otras tarjetas.
- Plataforma: Windows con D3D11 y Unity 2022.3.62f1c1 con URP 14.0.12 en modo Linear. No verificado en plataformas no D3D11, XR ni Player independiente.
- Opciones de despliegue: el proyecto se abre como proyecto de Unity (D:\StudioRender) y se ejecuta en el editor; no se ha generado una build independiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. StudioRender no es un modelo de IA y no se han proporcionado alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de inteligencia artificial: no debe evaluarse como tal ni utilizarse para tareas de generacion, razonamiento o vision.
- Licencia no declarada: no se especifica licencia en el repositorio, por lo que el uso comercial y la redistribucion quedan sin clarificar.
- Dependencia de plataforma: solo verificado en Windows con D3D11 y Unity 2022.3.62f1c1; no se ha probado en otras plataformas, XR ni builds independientes.
- Cobertura incompleta: no se han cubierto todas las familias de materiales, personajes, agua, GI dinamico ni la cadena completa de postprocesado original.
- Reutilizacion parcial: la logica de renderizado es reutilizable, pero no se restaura automaticamente el estilo completo; los datos de especies de arboles, campos climaticos y composicion de la escena completa requieren adaptacion especifica.
- Materiales nativos de URP: los materiales URP/Lit originales siguen su propia iluminacion y no estan controlados por los diagnosticos, viento, niebla ni AO de Studio.
- Sin soporte de transparencia diferida: disenado para objetos opacos y con recorte (alpha clip).
- Reversion manual: los scripts de restauracion requieren ejecucion explicita y confirmacion; no hay desinstalacion automatica.
- Sin datos de rendimiento comparativos ni benchmarks publicados, lo que dificulta evaluar su idoneidad frente a otras soluciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mess03/StudioRender
- Documentacion interna citada en la model card (rutas relativas al proyecto): Compare.html, RenderingScope.md, Trees.md, World.md, Stages.md, SliderSources.txt, SliderValidation.txt, TreeValidation.txt, WorldValidation.txt, Validation.txt
- Escenas de ejemplo: Assets/Lab/ReferenceLab.unity, Assets/Lab/Highland.unity, Assets/World/ReplayWorld.unity
- Scripts: Verify.ps1, RestoreBeforeSlider.ps1, RestoreBeforeTrees.ps1, Rollback.ps1
- No se han encontrado enlaces adicionales (papers, blogs, repos externos o demos) en la informacion proporcionada.
