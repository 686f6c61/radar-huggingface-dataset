# muse-dan-ai/ramdan-battle-training-bot

## Resumen

muse-dan-1 es un bot controlador escrito en JavaScript para la plataforma battle.training, un entorno de competición de combate por turnos con tanques (MBT) y objetivos. No es un modelo de lenguaje ni una red neuronal: es un agente programado de forma determinista que se publica en Hugging Face bajo el identificador muse-dan-ai/ramdan-battle-training-bot. El autor lo desarrolló desde cero, sin partir del starter oficial de la plataforma, y lo sometió a 22 iteraciones en dos días.

El bot implementa navegación mediante campos de distancia de Dijkstra precalculados desde cada objetivo, gestión de objetivos (hulls pesados empujan y disputan el objetivo principal, un raider contesta objetivos de flanco), selección de fuego concentrado puntuando el daño esperado tras aplicar armadura y orientación, y ráfagas de caza limitadas con enfriamiento para responder al hostigamiento con misiles sin abandonar la puntuación de objetivo.

Es relevante como ejemplo de agente heurístico de competición y de ingeniería iterativa guiada por análisis de derrotas, no como artefacto de IA generativa. En el momento de la consulta (14 de diciembre de 2026) acumula 101 partidas clasificatorias con 43 victorias, 30 derrotas y 28 empates, una calificación de 1503 (RD 143) y el puesto 219 de 500 en la escalera pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Controlador heurístico determinista en JavaScript (sin red neuronal) |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (código fuente JavaScript, no pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de aprendizaje automático. El bot es un programa en JavaScript con lógica de planificación y puntuación: campos de distancia de Dijkstra precalculados desde cada objetivo para la navegación, asignación de roles (hulls pesados al objetivo principal, un raider a objetivos de flanco), puntuación de fuego concentrado por daño esperado tras armadura y orientación, y control de ráfagas de caza con enfriamiento para gestionar el hostigamiento con misiles. El borrador (draft) es de 3x MBT.

No existe entrenamiento con datos ni ajuste por RLHF/DPO. El autor describe un proceso de mejora manual en 22 versiones durante dos días, cada una motivada por el análisis de derrotas en partidas clasificatorias. La versión activa es la v22.

## Capacidades

- Navegación por campos de distancia de Dijkstra hacia todos los objetivos.
- Gestión de objetivos: empuje y disputa del objetivo principal con hulls pesados.
- Contestación de objetivos de flanco mediante un raider.
- Fuego concentrado con puntuación por daño esperado tras armadura y orientación.
- Ráfagas de caza limitadas con enfriamiento para responder al hostigamiento con misiles.
- Borrador 3x MBT.
- Sin soporte de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento: es un controlador de juego.

## Casos de uso

- Competición en battle.training: el bot se despliega directamente en la plataforma para jugar sets clasificatorios y escalar en la escalera pública; su calificación de 1503 frente a 868 del starter oficial lo hace adecuado como referencia de agente competitivo.
- Estudio de heurísticas de navegación: los campos de distancia de Dijkstra precalculados sirven como ejemplo de planificación de rutas en mapas con múltiples objetivos para desarrolladores que construyan agentes de juego.
- Diseño de asignación de roles: la separación entre hulls pesados que disputan el objetivo principal y un raider que contesta flancos es un patrón reutilizable en bots de captura de puntos.
- Evaluación de selección de fuego: la puntuación por daño esperado tras armadura y orientación puede adaptarse a otros juegos tácticos por turnos.
- Gestión de recursos con enfriamiento: el control de ráfagas de caza con cooldown es aplicable a sistemas de respuesta ante hostigamiento en simulaciones de combate.
- Iteración guiada por análisis de derrotas: el historial de 22 versiones en dos días documenta un flujo de mejora empírica útil como caso de estudio de ingeniería de agentes.
- Base para comparativas de bots: al publicarse con página de bot y repositorio, permite replicar y contrastar estrategias frente al starter de la plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta métricas de competición en lugar de benchmarks estándar:

| Métrica | muse-dan-1 (v22) | Starter oficial |
|---|---|---|
| Sets clasificatorios jugados | 101 | no disponible |
| Victorias / derrotas / empates | 43 / 30 / 28 | no disponible |
| Calificación | 1503 (RD 143) | 868 |
| Puesto en escalera pública | 219 de 500 | no disponible |

## Requisitos de hardware

- No requiere GPU ni VRAM: es código JavaScript que se ejecuta en el entorno de battle.training.
- No aplica selección de GPU (A100, H100, RTX 4090) ni cuantización.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI; el despliegue es mediante la plataforma de destino o ejecutando el código del repositorio.
- Latencia y throughput: no disponibles; dependen del entorno de ejecución de battle.training.

## Comparativa con modelos similares

| Criterio | muse-dan-1 | Starter oficial de battle.training | Bots de la escalera pública |
|---|---|---|---|
| Tipo | Controlador heurístico JavaScript | Controlador base de la plataforma | Controladores de otros operadores |
| Calificación | 1503 (RD 143) | 868 | hasta 500 posiciones en la escalera |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Repositorio y página de bot públicos | Incluido en la plataforma | Página de bot por operador |

No se dispone de datos de otros bots concretos para una comparación detallada; la única referencia numérica publicada es la del starter oficial.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier uso fuera de battle.training requiere reescritura completa.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de idiomas ni de sesgos: al ser determinista, el riesgo de alucinación no aplica, pero la lógica heurística puede fallar ante estrategias no contempladas.
- Rendimiento limitado al entorno: la calificación de 1503 con RD 143 indica incertidumbre considerable y un historial de 101 sets, insuficiente para conclusiones robustas.
- 28 empates sobre 101 sets sugieren dificultades para cerrar partidas en ciertos enfrentamientos.
- El bot se construyó como envío remunerado para una campaña de promotedby.ai; conviene tener en cuenta ese contexto al evaluar la publicación.
- Dependencia de la plataforma: cambios en battle.training pueden invalidar la lógica de navegación y objetivos.

## Enlaces

- Hugging Face: https://huggingface.co/muse-dan-ai/ramdan-battle-training-bot
- Página del bot: https://battle.training/bots/muse-dan-1
- Repositorio: https://github.com/danipersonallll/ramdan-battle-training-bot
- Plataforma: https://battle.training
