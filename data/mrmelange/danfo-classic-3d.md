# MrMelange/Danfo-Classic-3D

## Resumen
Danfo Classic es un modelo 3D gratuito de un minibús amarillo clásico de Lagos (Nigeria), diseñado por Melange Studio y publicado por el usuario MrMelange en Hugging Face. No es un modelo de lenguaje ni de IA generativa: se trata de un activo 3D listo para usar que incluye dos variantes (limpia y "Lagos Street" con pegatinas, eslóganes pintados a mano, grafitis y óxido), un interior completo con salpicadero detallado y 84 piezas móviles con pivotes propios.

El activo se distribuye en formatos nativos de Blender 5.3, FBX y GLB, con una escala real de 4,42 m de longitud, 2,22 m de anchura (con espejos) y 1,97 m de altura. Su nivel de detalle es alto (815.951 triángulos en la versión limpia y 942.968 en la versión Lagos Street), por lo que está orientado a renderizado, animación, producción audiovisual y prototipado en motor, más que a su uso directo como principal en un videojuego ligero.

La relevancia del activo radica en que cubre un hueco poco atendido: los autores indican que no encontraron un danfo de Lagos decente cuando empezaron y decidieron modelarlo ellos mismos y publicarlo con licencia CC BY 4.0, lo que permite uso personal y comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (activo 3D; no es un modelo de IA ni de lenguaje) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | Blender 5.3 (.blend), FBX y GLB |

## Arquitectura y entrenamiento
No aplica: se trata de una malla poligonal de alta densidad creada en Blender, no de un modelo entrenado con parámetros. El autor indica que se realizó en Blender con asistencia de IA, bajo dirección de Melange Studio.

El activo incluye dos variantes: una versión limpia (815.951 triángulos) y una versión Lagos Street (942.968 triángulos) con calcomanías, eslóganes pintados a mano, spray tags y óxido. Dispone de 84 piezas animables con pivotes independientes (puertas delanteras, puertas laterales correderas, capó del motor, dirección, pedales, palanca de cambios, ruedas y suspensión, limpiaparabrisas, indicadores, manivelas de ventanilla, cinturones y adornos colgantes) y de una animación de demostración.

El interior es completo, con salpicadero de estilo Lagos (guantera practicable, radio y reproductor de casete, ventilador de pinza, paño con flecos y bandeja para el dinero). La escala es realista: 4,42 m de longitud, 2,22 m de anchura con espejos y 1,97 m de altura. Los materiales son de color plano y la única textura de imagen es la pantalla del mapa (1280 x 768); la mayor parte de las piezas carece de mapa UV.

## Capacidades
- Generación de activos 3D para renderizado, animación y producción audiovisual.
- Dos variantes predefinidas (limpia y Lagos Street) para escenas costumbristas o de alta fidelidad.
- Interior completamente modelado con salpicadero detallado y piezas practicables.
- 84 piezas animables con pivotes propios y animación de demostración incluida.
- Exportación a .blend (Blender 5.3), FBX y GLB.
- Formato GLB individual para carga rápida en visores y motores que lo soporten.
- Escala realista apta para composición de escenas a escala real.

## Casos de uso
- Producción audiovisual y renderizado: el modelo está pensado para render de alta fidelidad (815.951-942.968 triángulos), con lo que sirve para planos cercanos y animación de turntable en cortometrajes o piezas comerciales.
- Videojuegos con presupuesto alto de malla: puede emplearse como vehículo principal en juegos con LOD o en escenas de cámara fija; su nivel de detalle exige optimización previa para motores con presupuesto de triángulos reducido.
- Prototipado de escenas urbanas de Lagos: las dos variantes permiten recrear tráfico urbano nigeriano con un nivel de autenticidad visual superior al de assets genéricos.
- Motion graphics y publicidad: la animación de demostración de puertas, suspensiones y dirección permite usarlo en piezas de motion graphics sin gran trabajo de rigging adicional.
- Educación y divulgación: sirve como material de referencia visual para documentales, cursos de modelado 3D o estudios sobre transporte público en África Occidental.
- Base para retrofitting: los autores permiten uso comercial bajo CC BY 4.0, por lo que se puede re-texturizar, reducir la malla o exportar a otros formatos para integrarlo en pipelines personalizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no aplica: el activo no es un modelo de aprendizaje automático).

## Requisitos de hardware
- No aplica como modelo de IA; los requisitos dependen del software 3D usado para renderizar (Blender, Unreal, Unity, etc.).
- Ninguna GPU necesaria para el acto de inferencia; el coste computacional es de renderizado, y una 815.951-942.968 triángulos de malla exige GPU de gama media-alta para renderizado en tiempo real con materiales PBR complejos.
- Cabe en GPU de consumo (RTX 3060, 4060, etc.) para renderizado offline; para tiempo real se recomienda RTX 4070 o superior, o bien reducir la malla por debajo de 200.000 triángulos para motores como Unity o Unreal.
- Opciones de despliegue: Blender 5.3 (formato nativo), cualquier herramienta que importe FBX o GLB (Maya, 3ds Max, Unreal, Unity, Three.js, Godot, etc.).
- El autor indica que solo se ha probado en Blender 5.3, por lo que otros programas pueden requerir ajustes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible (no es un modelo de IA; no se han aportado datos comparativos con otros activos 3D).

## Limitaciones y advertencias
- Es un modelo de alta densidad (815.951-942.968 triángulos), no una versión ligera de juego; para motores con presupuesto reducido de triángulos requiere decimación u optimización manual.
- Los materiales son de color plano y la mayoría de las piezas carece de mapa UV; para usar texturas PBR en motor será necesario desplegar UVs y generar texturas.
- La única textura de imagen es la pantalla del mapa (1280 x 768).
- Solo se ha probado en Blender 5.3; es previsible encontrar problemas de importación, escalado o nomenclatura en otros programas.
- Licencia CC BY 4.0: permite uso personal y comercial, pero exige atribución ("Danfo Classic by Melange Studio") y conservación del aviso de licencia.
- Estilo original inspirado en los minibuses amarillos de Lagos; no es un modelo fiel a una marca o vehículo real concreto.
- El autor menciona que la realización contó con asistencia de IA, lo que puede ser relevante para pipelines con requisitos de procedencia.

## Enlaces
- Página en Hugging Face: https://huggingface.co/MrMelange/Danfo-Classic-3D
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Estudio autor: https://melangestudio.netlify.app/
- Turntable de demostración (dentro del repo): https://huggingface.co/MrMelange/Danfo-Classic-3D/resolve/main/Danfo%20Classic%20turntable.mp4
