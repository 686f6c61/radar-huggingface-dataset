# DTNTERXKXTOO/teemora-crowd-studio

## Resumen

TEEMORA Crowd Studio v1.1.0 es una extensión de Blender 4.2 LTS a 5.2+ LTS para simulación de multitudes mediante Geometry Nodes, acompanada de un compilador de prompts de IA local para seis motores de vídeo generativo. No es un modelo de lenguaje ni una red neuronal con pesos publicados: el repositorio de Hugging Face no contiene artefactos de modelo (tamano del repo 0,0 GB), sino el paquete distribuible de la extensión y su documentación. Lo desarrolla ONE CREW Studio / NVESTED REALITY LLC, con soporte en crew@nvestedreality.com.

El problema que aborda es concreto: en pipelines de VFX y de cine generado por IA, las multitudes renderizadas o generadas presentan comportamientos sincronizados (reacciones simultáneas, velocidades idénticas, clones visuales) que obligan a repetir renders y recortar en montaje. La extensión resuelve esto con staging de instancias sobre puntos, atributos por punto (`rot_z`, `scale_v`), gestión de estado mediante un handler `frame_change_post` con `foreach_set`, avoidance por hash espacial, coloración de grafos para evitar reacciones adyacentes iguales y propagación acústica escalonada.

La relevancia inmediata es de tipo operativo: la versión Core es gratuita y GPL-3.0-or-later, funciona sin dependencias externas (solo el Python y el NumPy incluidos en Blender, sin claves de API ni cuentas en la nube) y compila prompts para Wan 2.2, Seedance 2.0/2.5, Kling 2.0/3.0, LTX-2.5, Runway Gen-4 y MiniMax H3. La versión Pro Studio (69 dólares, pago único) anade aplicación web local de prompts, QA de vídeo con clasificador ML, exportadores a UE5 Niagara y Houdini y licencia comercial no GPL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: extensión de Blender (Geometry Nodes + handler Python `frame_change_post`); no es un modelo neuronal con pesos publicados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la interfaz y la documentación están en inglés) |
| Licencia | GPL-3.0-or-later (Core); licencia comercial no GPL para hasta 10 puestos en Pro Studio |
| Formato de pesos | no disponible; el repositorio contiene un ZIP instalable de extensión de Blender (`teemora_crowd_studio_v1_1_0.zip`) y activos de imagen |

Metadatos del repositorio: ID `DTNTERXKXTOO/teemora-crowd-studio`, autor `DTNTERXKXTOO`, librería declarada `ltx`, pipeline no disponible, creado y actualizado el 2027-01-01, 0 descargas y 0 likes.

## Arquitectura y entrenamiento

La pieza central es una extensión de Blender que instancia geometría sobre puntos mediante el nodo `Instance on Points` de Geometry Nodes, con dos atributos por punto: `rot_z` para la orientación en el plano y `scale_v` para la variación de escala. La animación se actualiza con un handler `frame_change_post` que escribe los atributos con `foreach_set`, lo que reduce el coste de evaluación por frame y permite un scrubbing fluido de la línea de tiempo con cientos de instancias.

Sobre esa base se ejecutan cuatro presets autónomos con lógica de simulación propia: Battle Clash / Horde Siege (terreno de cresta 3D, pilares de cobertura, avoidance por hash espacial, melés, rutas de moral y bajas persistentes), Live Studio Audience (graderío curvo en anfiteatro, coloración de grafos para que ningún vecino adyacente comparta estilo de reacción, contagio acústico escalonado y caída emocional natural), Tactical Squad Blitz y Urban Evacuation (histéresis de huida civil, personas héroe variables, rapport y barreras de peligro). La versión 1.1.0 anade un módulo Combined-Arms Aerial, Armor & Capital-Ship Audit conaviación de combate 6-DOF, cobertura de blindados terrestres, andanadas horizontales cielo-a-cielo entre naves capitales con escombros en caída, bloqueo de alianzas con 0 % de fuego amigo y un validador de cámara con eje de batalla a 180 grados.

No se documenta entrenamiento de red neuronal alguna ni proceso de RLHF/DPO. El único componente descrito como ML es el clasificador incluido en Pro Studio (`video_check`, con salidas USE / USE-TRIM / SKIP), del que la model card indica que procede de Kaggle sin especificar arquitectura, datos de entrenamiento ni métricas.

## Capacidades

- Staging de multitudes en Blender con Geometry Nodes sobre `Instance on Points`, atributos por punto y actualización eficiente por frame.
- Cuatro presets de simulación: choque de batalla/sitio de horda, público de estudio en directo, escuadrón táctico y evacuación urbana con personajes civiles variables.
- Módulo aéreo, blindado y de naves capitales con combate 6-DOF, bloqueo de alianza (0 % fuego amigo) y validador de cámara de eje a 180 grados.
- Intercambio de mallas propio con un clic para personajes o props personalizados.
- Compilador de prompts de multitud para seis motores: Wan 2.2, Seedance 2.0/2.5, Kling 2.0/3.0, LTX-2.5, Runway Gen-4 y MiniMax H3.
- Linter Clone-Killer y Action Pace Lock de 30 reglas que filtra los prompts antes de enviarlos al motor de vídeo.
- En Pro Studio: aplicación web local de prompts sin Blender, QA local de vídeo con clasificador ML, exportación de CSV con eje Z-up para UE5 Niagara y Houdini, y packs de prompts de batalla y público listos para usar.
- No se documentan capacidades de tool calling, razonamiento multi-paso a nivel de modelo, visión ni audio, ni soporte multilingüe más allá del inglés de la documentación.

## Casos de uso

- Shot de batalla para serie de ciencia ficción o indie: se genera el terreno de cresta, los pilares de cobertura y la horda con avoidance por hash espacial; las bajas persistentes y el enrutado por moral evitan que el ejército avance en formación uniforme. Encaja en pipelines con pocas horas de render locales.
- Público de programa de entrevistas o podcast: el preset Live Studio Audience construye el anfiteatro curvo y usa coloración de grafos para que ningún vecino comparta estilo de reacción, con contagio acústico escalonado, eliminando el efecto de carcajada sincronizada.
- Evacuación civil en plano de catástrofe: la histéresis de huida y las personas héroe variables producen comportamiento heterogéneo en lugar de una muchedumbre que se desplaza a una velocidad idéntica.
- Batalla aérea y naval para VFX: el módulo Combined-Arms con 6-DOF y andanadas de naves capitales con escombros permite ensayar planos de dogfight y de choque entre capitales sin salir de Blender.
- Generación de prompts para vídeo IA en producción: el compilador de seis motores traduce una escena de multitud a prompts específicos para Wan 2.2, Seedance, Kling, LTX-2.5, Runway Gen-4 o MiniMax H3, y el linter de 30 reglas rechaza configuraciones proclives a clones antes de gastar créditos de render.
- Integración en pipeline de VFX mixto: con Pro Studio se exporta la simulación a CSV Z-up para UE5 Niagara y Houdini, de modo que la misma multitud desplegada en Blender pueda replicarse en un entorno de motor o en un DOP de Houdini.
- Limpieza de render en postproducción: el `video_check` de Pro Studio clasifica clips como USE, USE-TRIM o SKIP, lo que permite descartar de forma automática los planos con multitud mal resuelta antes de llegar a la sala de montaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay métricas numéricas de rendimiento de simulación (instancias por segundo, tiempos de evaluación por frame, consumo de memoria) publicadas en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- No aplica VRAM de modelo: el repositorio no contiene pesos y la extensión se ejecuta con el Python y el NumPy empaquetados en Blender.
- Requisito de software: Blender 4.2 LTS hasta 5.2+ LTS, sin `pip install`, sin claves de API y sin cuentas en la nube.
- Hardware de referencia: el coste computacional depende del número de instancias de la multitud y de la evaluación de Geometry Nodes, no de un modelo de IA. No se publican cifras de throughput ni de latencia.
- GPU recomendadas: no disponibles en la documentación; por tratarse de una extensión de Blender, el límite práctico lo marcan el visor y el render del propio Blender.
- Opciones de despliegue: instalación como extensión de Blender mediante arrastrar y soltar el ZIP o mediante `Edit > Preferences > Get Extensions > Install from Disk`. La aplicación web de prompts de Pro Studio se ejecuta en navegador de forma local.
- No se documenta compatibilidad con servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no hay modelo subyacente que servir.

## Comparativa con modelos similares

No se han identificado alternativas comparables con datos verificables en la información proporcionada. La comparación más directa disponible es entre las dos ediciones del propio producto:

| Criterio | Free Core (0 USD, GPL-3.0-or-later) | Pro Studio (69 USD, pago unico) |
|---|---|---|
| Extension Geometry Nodes para Blender 4.2 / 5.x | Si | Si |
| 4 presets de multitud y modulos 1.1.0 | Si | Si |
| Compilador de prompts de 6 motores con linter de 30 reglas | Si | Si |
| Aplicacion web local de prompts | No | Si |
| QA local de video (`video_check`, clasificador de Kaggle) | No | Si |
| Exportador CSV Z-up para UE5 Niagara y Houdini | No | Si |
| Packs de prompts de batalla y publico | No | Si |
| Licencia comercial no GPL (hasta 10 puestos) y soporte prioritario | No | Si |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en el mismo segundo, por lo que no existe evidencia pública de adopción ni de validación independiente de los presets o del linter.
- No hay pesos de modelo en el repositorio; cualquier expectativa de cargar este ID como modelo de IA en un framework de inferencia fallará.
- El linter de 30 reglas y el compilador de prompts son lógica heurística declarada por el autor; no se publican métricas que cuantifiquen la reducción efectiva de clones en los motores de vídeo objetivo.
- El clasificador ML de `video_check` solo se describe como procedente de Kaggle, sin arquitectura, conjunto de datos ni métricas, por lo que no hay forma de conocer su tasa de error.
- La licencia GPL-3.0-or-later del Core tiene implicaciones copyleft para integraciones: el uso en estudios, agencias o equipos SaaS con requisitos de licencia propietaria exige la licencia comercial no GPL de Pro Studio o contactar con el autor.
- El aviso de la model card sobre el comportamiento de multitudes (reacciones sincronizadas, avance en formación) describe una mejora esperada, no un resultado medido; conviene validar los presets en el shot concreto antes de comprometer un render.
- No se indican idiomas soportados en los metadatos de Hugging Face y la documentación está únicamente en inglés.
- La compatibilidad se limita a Blender 4.2 LTS a 5.2+ LTS; versiones anteriores no están soportadas según la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DTNTERXKXTOO/teemora-crowd-studio
- Releases en GitHub (v1.1.0): https://github.com/DTNTERXKX/teemora-crowd-studio/releases/tag/v1.1.0
- Descarga en Gumroad (0 USD o superior): https://nvestedreality.gumroad.com/l/one-crew-teemora
- Contacto de soporte y licencias comerciales: crew@nvestedreality.com
